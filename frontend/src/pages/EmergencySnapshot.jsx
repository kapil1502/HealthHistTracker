import { useState } from 'react';
import { Row, Col, Card, Typography, Button, Tag, Divider, Empty } from 'antd';
import { PhoneOutlined, SafetyCertificateOutlined } from '@ant-design/icons';
import MultimodalInput from '../components/MultimodalInput';

const { Title, Text } = Typography;

export default function EmergencySnapshot() {
  const [medicalRecords, setMedicalRecords] = useState([]);

  const handleDataHarmonized = (data) => {
    setMedicalRecords((prev) => [...prev, data]);
  };

  return (
    <div>
      <Row gutter={[24, 24]}>
        {/* Urgent Info Column */}
        <Col xs={24} md={16}>
          <Card 
            role="region" aria-label="Critical Active Allergies"
            title={<Title level={3} style={{ color: '#ff4d4f', margin: 0 }}>ACTIVE ALLERGIES</Title>} 
            bordered={false} 
            style={{ background: '#2b1515', borderColor: '#a8071a', marginBottom: '24px' }}
          >
            <Text style={{ fontSize: '24px', fontWeight: 'bold', color: '#ffccc7' }}>
              PENICILLIN (Anaphylaxis)
            </Text>
          </Card>

          <Card role="region" aria-label="Parsed Current Medications" title={<Title level={3} style={{ margin: 0 }}>Current Medications</Title>} bordered={false}>
            {medicalRecords.length === 0 ? (
              <Empty description="No medications recorded yet." />
            ) : (
              medicalRecords.map((record, index) => (
                <div key={index}>
                  <Row justify="space-between" align="middle">
                    <Col>
                      <Text strong style={{ fontSize: '20px' }}>
                        {record.fhir_resource.medicationCodeableConcept.coding[0].display}
                      </Text>
                      <br/>
                      <Text type="secondary">
                        Dosage: {record.fhir_resource.dosage[0].text}
                      </Text>
                      {record.resource_id && (
                        <div style={{ marginTop: '8px' }}>
                          <Text type="secondary" style={{ fontSize: '12px' }}>
                            FHIR Store Ref: {record.resource_id}
                          </Text>
                        </div>
                      )}
                    </Col>
                    <Col>
                      <Tag color={record.status === 'verified' ? "success" : "warning"} icon={<SafetyCertificateOutlined />}>
                        {record.status.toUpperCase()}
                      </Tag>
                    </Col>
                  </Row>
                  <Divider />
                </div>
              ))
            )}
          </Card>
        </Col>

        {/* Action Column */}
        <Col xs={24} md={8}>
          <Card role="region" aria-label="Emergency Proxies Links" title={<Title level={3} style={{ margin: 0 }}>Emergency Contact</Title>} bordered={false} style={{ marginBottom: '24px' }}>
            <Button aria-label="Dial Emergency Proxy Immediate" type="primary" danger size="large" icon={<PhoneOutlined />} style={{ width: '100%', height: '80px', fontSize: '22px' }}>
              Dial Proxxy
            </Button>
          </Card>
          
          <Card role="region" aria-label="Upload New Medical Records" title={<Title level={3} style={{ margin: 0 }}>Input New Data</Title>} bordered={false}>
             <MultimodalInput onHarmonized={handleDataHarmonized} />
          </Card>
        </Col>
      </Row>
    </div>
  );
}
