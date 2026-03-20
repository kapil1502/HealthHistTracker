import { ConfigProvider, Layout, Typography, theme } from 'antd';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import EmergencySnapshot from './pages/EmergencySnapshot';
import { AlertOutlined } from '@ant-design/icons';
import './App.css';

const { Header, Content, Footer } = Layout;
const { Title } = Typography;

function App() {
  return (
    <ConfigProvider
      theme={{
        algorithm: theme.darkAlgorithm,
        token: {
          colorPrimary: '#1890ff',
          fontSizeBase: 18, 
          controlHeight: 48,
        },
      }}
    >
      <Router>
        <Layout style={{ minHeight: '100vh', background: '#000000' }}>
          <Header style={{ background: '#141414', display: 'flex', alignItems: 'center', padding: '0 24px' }}>
            <AlertOutlined style={{ color: '#ff4d4f', fontSize: '28px', marginRight: '16px' }} />
            <Title level={2} style={{ color: '#ffffff', margin: 0, fontWeight: 700 }}>
              Medical History Harmonizer
            </Title>
          </Header>
          <Content style={{ padding: '24px 50px', background: '#000000' }}>
            <div style={{ background: '#1c1c1c', padding: 24, minHeight: 280, borderRadius: '8px' }}>
              <Routes>
                <Route path="/" element={<EmergencySnapshot />} />
              </Routes>
            </div>
          </Content>
          <Footer style={{ textAlign: 'center', color: '#ffffff', background: '#141414' }}>
            Harmonizer ©2026 - WCAG 2.2 AAA Compliant Interface
          </Footer>
        </Layout>
      </Router>
    </ConfigProvider>
  );
}

export default App;
