import { BulbOutlined, RocketOutlined, ThunderboltOutlined } from '@ant-design/icons';
import { Alert, Button, Card, Col, Form, Input, Layout, Row, Space, Statistic, Switch, Typography } from 'antd';
import { useMemo, useState } from 'react';

import { runMarketingWorkflow, streamMarketingWorkflow } from './services/api';

const { Header, Content } = Layout;
const { Paragraph, Text, Title } = Typography;

const defaultValues = {
  customer_domain: 'https://www.emqx.com',
  supplemental_domains:
    'https://www.hivemq.com\nhttps://www.vernemq.com\nhttps://mosquitto.org',
  project_description:
    'EMQX 是面向物联网、车联网和工业互联网场景的云原生 MQTT 消息中间件，帮助企业实现海量设备连接、实时消息传输和数据集成。',
  stream: true,
};

function App() {
  const [form] = Form.useForm();
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState('');
  const [error, setError] = useState('');
  const [runStatus, setRunStatus] = useState({
    status: 'idle',
    statusMessage: '等待启动',
    elapsedSeconds: 0,
    heartbeatCount: 0,
    receivedLines: 0,
  });

  const statusText = useMemo(() => {
    if (loading) return 'CrewAI 正在执行市场分析与内容创作，完整流程可能需要数分钟。';
    if (result) return '已生成营销内容。';
    return '填写主网站、补充网站和项目描述后启动工作流。';
  }, [loading, result]);

  const handleFinish = async (values) => {
    setLoading(true);
    setResult('');
    setError('');
    setRunStatus({
      status: 'starting',
      statusMessage: '正在发送请求。',
      elapsedSeconds: 0,
      heartbeatCount: 0,
      receivedLines: 0,
    });

    try {
      if (values.stream) {
        await streamMarketingWorkflow(values, (content) => {
          setResult((current) => `${current}${content}`);
          setRunStatus((current) => ({
            ...current,
            status: 'receiving',
            statusMessage: '正在接收生成结果。',
            receivedLines: current.receivedLines + content.split('\n').filter(Boolean).length,
          }));
        }, (status) => {
          setRunStatus((current) => ({
            ...current,
            status: status.status || current.status,
            statusMessage: status.statusMessage || current.statusMessage,
            elapsedSeconds: status.elapsedSeconds ?? current.elapsedSeconds,
            heartbeatCount:
              status.status === 'workflow_running'
                ? current.heartbeatCount + 1
                : current.heartbeatCount,
          }));
        });
      } else {
        const content = await runMarketingWorkflow(values);
        setResult(content);
        setRunStatus((current) => ({
          ...current,
          status: 'done',
          statusMessage: '已收到完整结果。',
          receivedLines: content.split('\n').filter(Boolean).length,
        }));
      }
    } catch (err) {
      setError(err?.message || '执行失败，请检查后端服务和环境变量。');
      setRunStatus((current) => ({
        ...current,
        status: 'error',
        statusMessage: '执行失败。',
      }));
    } finally {
      setLoading(false);
    }
  };

  return (
    <Layout className="app-shell">
      <Header className="app-header">
        <div>
          <Text className="eyebrow">CrewAI Marketing Automation</Text>
          <Title level={1}>智能营销自动化工作台</Title>
        </div>
        <Space className="header-stats" size={12}>
          <span><RocketOutlined /> FastAPI</span>
          <span><ThunderboltOutlined /> CrewAI</span>
          <span><BulbOutlined /> React</span>
        </Space>
      </Header>

      <Content className="app-content">
        <Row gutter={[20, 20]}>
          <Col xs={24} lg={9}>
            <Card className="panel" title="任务输入">
              <Form
                form={form}
                layout="vertical"
                initialValues={defaultValues}
                onFinish={handleFinish}
              >
                <Form.Item
                  label="客户网站"
                  name="customer_domain"
                  rules={[{ required: true, message: '请输入客户网站' }]}
                >
                  <Input size="large" placeholder="https://www.emqx.com" />
                </Form.Item>

                <Form.Item
                  label="补充参考网站"
                  name="supplemental_domains"
                  tooltip="可填写竞品官网、产品文档、案例页、行业文章等；一行一个，也支持逗号分隔。"
                >
                  <Input.TextArea
                    rows={4}
                    placeholder={'https://www.hivemq.com\nhttps://www.vernemq.com\nhttps://mosquitto.org'}
                  />
                </Form.Item>

                <Form.Item
                  label="项目描述"
                  name="project_description"
                  rules={[{ required: true, message: '请输入项目描述' }]}
                >
                  <Input.TextArea
                    rows={8}
                    placeholder="描述产品、目标市场、营销目标或当前挑战"
                    showCount
                    maxLength={1200}
                  />
                </Form.Item>

                <Form.Item
                  label="SSE 流式展示"
                  name="stream"
                  valuePropName="checked"
                >
                  <Switch checkedChildren="开启" unCheckedChildren="关闭" />
                </Form.Item>

                <Button type="primary" htmlType="submit" loading={loading} block size="large">
                  启动营销工作流
                </Button>
              </Form>
            </Card>
          </Col>

          <Col xs={24} lg={15}>
            <Card
              className="panel result-panel"
              title="生成结果"
              extra={<Text type={loading ? 'warning' : 'secondary'}>{statusText}</Text>}
            >
              {error ? <Alert type="error" showIcon message={error} /> : null}
              <div className="run-status">
                <Statistic title="运行状态" value={runStatus.statusMessage} />
                <Statistic title="已用时间" value={`${runStatus.elapsedSeconds}s`} />
                <Statistic title="心跳次数" value={runStatus.heartbeatCount} />
                <Statistic title="结果行数" value={runStatus.receivedLines} />
              </div>
              {!result && !error ? (
                <div className="empty-state">
                  <Title level={3}>等待生成</Title>
                  <Paragraph>
                    输出会包含市场洞察、营销策略、活动创意和可直接复用的营销文案。
                  </Paragraph>
                </div>
              ) : (
                <pre className="result-content">{result}</pre>
              )}
            </Card>
          </Col>
        </Row>
      </Content>
    </Layout>
  );
}

export default App;
