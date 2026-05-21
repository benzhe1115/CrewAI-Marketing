import { useState } from 'react'
import { Layout, Typography, Form, Input, Button, Card, Switch, Spin, Alert, Space, message } from 'antd'
import { SendOutlined, RobotOutlined } from '@ant-design/icons'
import { crewAIService } from './services/api'

const { Header, Content } = Layout
const { Title, Text } = Typography
const { TextArea } = Input

function App() {
  const [form] = Form.useForm()
  const [loading, setLoading] = useState(false)
  const [stream, setStream] = useState(true)
  const [result, setResult] = useState('')

  const onFinish = async (values) => {
    setLoading(true)
    setResult('')

    try {
      if (stream) {
        await crewAIService.chat(
          values.customerDomain,
          values.projectDescription,
          true,
          (chunk) => setResult(chunk)
        )
      } else {
        const response = await crewAIService.chat(
          values.customerDomain,
          values.projectDescription,
          false
        )
        setResult(response)
      }
      message.success('生成完成！')
    } catch (error) {
      console.error('请求失败:', error)
      message.error('请求失败，请检查后端服务是否启动')
    } finally {
      setLoading(false)
    }
  }

  return (
    <Layout style={{ minHeight: '100vh', background: '#f0f2f5' }}>
      <Header style={{ background: '#fff', boxShadow: '0 2px 8px rgba(0,0,0,0.1)' }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: '12px' }}>
          <RobotOutlined style={{ fontSize: '28px', color: '#1890ff' }} />
          <Title level={3} style={{ margin: 0, color: '#333' }}>
            CrewAI 智能营销助手
          </Title>
        </div>
      </Header>

      <Content style={{ padding: '40px 20px' }}>
        <div style={{ maxWidth: '1200px', margin: '0 auto' }}>
          <div style={{ display: 'grid', gridTemplateColumns: '400px 1fr', gap: '24px' }}>
            <Card title="输入参数" extra={<Space>流式 <Switch checked={stream} onChange={setStream} /></Space>}>
              <Form
                form={form}
                layout="vertical"
                onFinish={onFinish}
                initialValues={{
                  customerDomain: 'https://example.com',
                  projectDescription: '智能家居产品推广'
                }}
              >
                <Form.Item
                  label="客户域名"
                  name="customerDomain"
                  rules={[{ required: true, message: '请输入客户域名' }]}
                >
                  <Input placeholder="https://example.com" prefix="🌐" />
                </Form.Item>

                <Form.Item
                  label="项目描述"
                  name="projectDescription"
                  rules={[{ required: true, message: '请输入项目描述' }]}
                >
                  <TextArea
                    rows={6}
                    placeholder="请输入您的项目描述，例如：智能家居产品推广"
                  />
                </Form.Item>

                <Form.Item>
                  <Button
                    type="primary"
                    htmlType="submit"
                    loading={loading}
                    block
                    size="large"
                    icon={<SendOutlined />}
                  >
                    {loading ? '生成中...' : '开始生成'}
                  </Button>
                </Form.Item>
              </Form>

              <Alert
                message="提示"
                description="请确保后端服务已在 localhost:8012 端口启动"
                type="info"
                showIcon
              />
            </Card>

            <Card title="营销方案" extra={loading ? <Spin size="small" /> : null}>
              {loading && !result ? (
                <div style={{ textAlign: 'center', padding: '60px 0' }}>
                  <Spin size="large" tip="正在生成营销方案..." />
                </div>
              ) : result ? (
                <div style={{ 
                  whiteSpace: 'pre-wrap',
                  lineHeight: '1.8',
                  color: '#333'
                }}>
                  {result}
                </div>
              ) : (
                <div style={{ textAlign: 'center', padding: '60px 0', color: '#999' }}>
                  <RobotOutlined style={{ fontSize: '48px', marginBottom: '16px' }} />
                  <p>请填写左侧表单并点击"开始生成"</p>
                </div>
              )}
            </Card>
          </div>
        </div>
      </Content>
    </Layout>
  )
}

export default App
