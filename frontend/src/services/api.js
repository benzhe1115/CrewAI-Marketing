import axios from 'axios';

const endpoint = '/v1/chat/completions';

export function buildPayload(values) {
  const supplementalDomains = String(values.supplemental_domains || '')
    .split(/\n|,/)
    .map((item) => item.trim())
    .filter(Boolean);

  return {
    stream: Boolean(values.stream),
    messages: [
      {
        role: 'user',
        customer_domain: values.customer_domain,
        project_description: values.project_description,
        supplemental_domains: supplementalDomains,
      },
    ],
  };
}

export async function runMarketingWorkflow(values) {
  const response = await axios.post(endpoint, buildPayload({ ...values, stream: false }), {
    timeout: 900000,
  });

  return response.data?.choices?.[0]?.message?.content || '';
}

export async function streamMarketingWorkflow(values, onMessage, onStatus) {
  const response = await fetch(endpoint, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      Accept: 'text/event-stream',
    },
    body: JSON.stringify(buildPayload({ ...values, stream: true })),
  });

  if (!response.ok || !response.body) {
    throw new Error(`请求失败：${response.status} ${response.statusText}`);
  }

  onStatus?.({
    status: 'connected',
    statusMessage: '已连接后端，等待 CrewAI 执行。',
    elapsedSeconds: 0,
  });

  const reader = response.body.getReader();
  const decoder = new TextDecoder('utf-8');
  let buffer = '';

  while (true) {
    const { done, value } = await reader.read();
    if (done) break;

    buffer += decoder.decode(value, { stream: true });
    const events = buffer.split('\n\n');
    buffer = events.pop() || '';

    for (const event of events) {
      const line = event
        .split('\n')
        .find((item) => item.startsWith('data: '));

      if (!line) continue;

      const data = line.slice(6).trim();
      if (data === '[DONE]') return;

      const chunk = JSON.parse(data);
      if (chunk?.status) {
        onStatus?.({
          status: chunk.status,
          statusMessage: chunk.status_message,
          elapsedSeconds: chunk.elapsed_seconds,
        });
      }

      const content = chunk?.choices?.[0]?.delta?.content || '';
      if (content) onMessage(content);
    }
  }
}
