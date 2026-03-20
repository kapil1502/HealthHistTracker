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
      const response = await axios.post('/api/v1/harmonize', {
        user_input: values.userInput,
        patient_id: "patient-001"
      });
      
      if (response.data.status === "verified" || response.data.status === "requires_review") {
        message.success("Successfully processed!");
        onHarmonized(response.data.fhir_resource);
        form.resetFields();
      }
    } catch (error) {
      message.error("Failed to connect to Harmonizer API.");
    } finally {
      setLoading(false);
    }
  };

  const handleFileUpload = async (file, type) => {
    setLoading(true);
    const formData = new FormData();
    formData.append('file', file);
    formData.append('patient_id', "patient-001");

    try {
      const response = await axios.post('/api/v1/process-file', formData, {
        headers: { 'Content-Type': 'multipart/form-data' }
      });
      
      if (response.data.status === "verified" || response.data.status === "requires_review") {
        message.success(`File processed via Google Cloud ${type === 'audio' ? 'Speech' : 'Vision'}!`);
        onHarmonized(response.data.fhir_resource);
      }
    } catch (error) {
      message.error(`Failed to process ${type} file.`);
    } finally {
      setLoading(false);
    }
    return false; // Prevent AntD default upload
  };

  return (
    <Spin spinning={loading} tip="Synergizing Google Cloud AI (Vertex, STT, Healthcare)...">
      <div style={{ display: 'flex', flexDirection: 'column', gap: '16px' }}>
        {/* Screen Reader Live Region */}
        <div aria-live="polite" style={{ position: 'absolute', width: '1px', height: '1px', overflow: 'hidden' }}>
          {loading ? "System is extracting entities using AI. Please wait." : "System ready for input."}
        </div>

        <Upload maxCount={1} beforeUpload={(file) => handleFileUpload(file, 'image')} showUploadList={false}>
          <Button aria-label="Upload Photo Button" icon={<UploadOutlined />} style={{ width: '100%', height: '60px', fontSize: '18px' }}>
            Upload Photo (GCS + Vision)
          </Button>
        </Upload>
        
        <Upload maxCount={1} beforeUpload={(file) => handleFileUpload(file, 'audio')} showUploadList={false}>
          <Button aria-label="Record Voice Memo Button" icon={<AudioOutlined />} style={{ width: '100%', height: '60px', fontSize: '18px' }}>
            Upload Voice (GCS + STT)
          </Button>
        </Upload>
        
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
