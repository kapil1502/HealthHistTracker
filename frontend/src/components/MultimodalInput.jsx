import { useState } from 'react';
import { Upload, Button, Input, message, Form, Spin } from 'antd';
import { UploadOutlined, AudioOutlined, SendOutlined } from '@ant-design/icons';
import axios from 'axios';

export default function MultimodalInput({ onHarmonized }) {
  const [loading, setLoading] = useState(false);
  const [form] = Form.useForm();

  const handleTextSubmit = async (values) => {
    if (!values.userInput) return;
    setLoading(true);
    try {
      // Connects to FastAPI backend
      const response = await axios.post('http://localhost:8000/api/v1/harmonize', {
        user_input: values.userInput,
        patient_id: "patient-001"
      });
      
      if (response.data.status === "success") {
        message.success("Successfully harmonized and verified!");
        onHarmonized(response.data.fhir_resource);
        form.resetFields();
      } else {
        message.warning("Data extracted but requires manual review.");
      }
    } catch (error) {
      message.error("Failed to connect to Harmonizer API.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <Spin spinning={loading} tip="Analyzing with Gemini 1.5 Flash...">
      <div style={{ display: 'flex', flexDirection: 'column', gap: '16px' }}>
        {/* Screen Reader Live Region */}
        <div aria-live="polite" style={{ position: 'absolute', width: '1px', height: '1px', overflow: 'hidden' }}>
          {loading ? "System is extracting entities using AI. Please wait." : "System ready for input."}
        </div>

        <Upload maxCount={1} beforeUpload={() => false}>
          <Button aria-label="Upload Photo Button" icon={<UploadOutlined />} style={{ width: '100%', height: '60px', fontSize: '18px' }}>
            Upload Photo
          </Button>
        </Upload>
        
        <Button aria-label="Record Voice Memo Button" icon={<AudioOutlined />} style={{ width: '100%', height: '60px', fontSize: '18px' }}>
          Voice Memo
        </Button>
        
        <Form form={form} onFinish={handleTextSubmit} layout="vertical">
          <Form.Item name="userInput" rules={[{ required: true, message: 'Please input text' }]}>
             <Input.TextArea 
              aria-label="Manual Medical Data Text Input Box"
              rows={4} 
              placeholder="e.g. I take that red heart pill every morning" 
              style={{ fontSize: '18px' }}
             />
          </Form.Item>
          <Form.Item>
            <Button aria-label="Submit Text Analysis Request" type="primary" htmlType="submit" icon={<SendOutlined />} style={{ width: '100%', height: '60px', fontSize: '18px' }}>
              Process Text
            </Button>
          </Form.Item>
        </Form>
      </div>
    </Spin>
  );
}
