import axios from 'axios'

const API_BASE_URL = '/v1'

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json'
  }
})

export const crewAIService = {
  async chat(customerDomain, projectDescription, stream = false, onChunk = null) {
    if (stream) {
      return this.chatStream(customerDomain, projectDescription, onChunk)
    }

    const response = await api.post('/chat/completions', {
      messages: [
        {
          role: 'user',
          customer_domain: customerDomain,
          project_description: projectDescription
        }
      ],
      stream: false
    })

    return response.data.choices[0].message.content
  },

  async chatStream(customerDomain, projectDescription, onChunk) {
    const response = await fetch(`${API_BASE_URL}/chat/completions`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        messages: [
          {
            role: 'user',
            customer_domain: customerDomain,
            project_description: projectDescription
          }
        ],
        stream: true
      })
    })

    const reader = response.body.getReader()
    const decoder = new TextDecoder()
    let fullContent = ''

    while (true) {
      const { done, value } = await reader.read()
      if (done) break

      const chunk = decoder.decode(value, { stream: true })
      const lines = chunk.split('\n').filter(line => line.trim())

      for (const line of lines) {
        if (line.startsWith('data: ')) {
          const dataStr = line.slice(6)
          if (dataStr === '[DONE]') continue

          try {
            const data = JSON.parse(dataStr)
            if (data.choices && data.choices[0]?.delta?.content) {
              const content = data.choices[0].delta.content
              fullContent += content
              onChunk && onChunk(fullContent)
            }
          } catch (e) {
            console.error('解析流式数据失败:', e)
          }
        }
      }
    }

    return fullContent
  }
}
