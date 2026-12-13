
# Smart Data Centre Monitoring & Control System

![Python](https://img.shields.io/badge/Python-3.11%2B-blue)
![Node-RED](https://img.shields.io/badge/Node--RED-Dashboard-red)
![AWS](https://img.shields.io/badge/AWS-Cloud-orange)
![MQTT](https://img.shields.io/badge/MQTT-IoT-purple)
![Status](https://img.shields.io/badge/Status-Completed-success)

## 1. Project Overview

The Smart Data Centre Monitoring & Control System is a simulated
Cyber-Physical System (CPS) designed to monitor environmental and
operational conditions across five data centre server racks.

The system integrates Python-based sensor simulation, MQTT messaging,
Node-RED dashboards, rule-based predictive analytics, automated
emergency responses and AWS cloud notification services.

The project demonstrates how operational technology, information
technology and cloud computing can be integrated to support
infrastructure monitoring, operational resilience and incident response.

This project originated from a Cyber-Physical Systems (CPS)
group assignment undertaken during my Diploma of Applied
Technologies at Swinburne. The system was subsequently adapted,
refined and extended for my professional portfolio.


## 2. Project Objectives

- Monitor environmental and operational conditions across five racks.
- Validate incoming sensor measurements.
- Detect abnormal operating conditions and sensor faults.
- Identify potential equipment failures using rule-based analytics.
- Implement automated emergency shutdown and cooling responses.
- Provide centralised and individual rack monitoring dashboards.
- Deliver cloud-based incident notifications.
- Protect cloud API endpoints through authentication.
- Implement cloud logging and operational monitoring.

## 3. System Architecture

![Smart Data Centre Architecture](docs/SmartDataCentre_Architecture.png)

The architecture consists of five principal layers:

| Layer | Technology | Responsibility |
|---|---|---|
| Sensor simulation | Python | Generate simulated sensor measurements |
| Communication | MQTT / HiveMQ | Transport sensor telemetry |
| Processing and control | Node-RED | Validation, analytics and automated responses |
| Visualisation | Node-RED Dashboard | Real-time monitoring and manual controls |
| Cloud integration | AWS | Authentication, notifications and logging |

The editable architecture diagram is available in the `docs` directory.

## 4. Technologies Used

### Programming and Integration

- Python 3.11+
- JavaScript
- JSON
- Node-RED
- Eclipse Paho MQTT
- HiveMQ MQTT broker
- Git and GitHub

### AWS Cloud Services

- Amazon API Gateway
- AWS Lambda
- Amazon Simple Notification Service (SNS)
- Amazon CloudWatch
- AWS Identity and Access Management (IAM)
- AWS Resource Groups

The AWS notification infrastructure is deployed in the Asia Pacific
(Melbourne) region, `ap-southeast-4`.

## 5. Sensor Monitoring

The system monitors six sensor types across five simulated server racks,
representing 30 individual sensor measurements.

| Sensor | Measurement |
|---|---|
| Temperature | Thermal operating conditions |
| Humidity | Environmental moisture levels |
| Power consumption | Electrical power usage |
| Vibration | Mechanical operating conditions |
| Smoke level | Potential fire conditions |
| Airflow | Cooling and ventilation performance |

Incoming measurements are processed through validation, anomaly
detection and risk assessment logic.

The simulator also generates missing values, out-of-range measurements
and abnormal operating conditions to demonstrate fault handling.

## 6. Dashboard and Visualisation

The system provides a centralised monitoring dashboard and five
individual rack dashboards.

Dashboard capabilities include:

- Real-time sensor measurements.
- Historical sensor charts.
- Individual sensor status indicators.
- Rack-level risk indicators.
- Centralised system status.
- Emergency shutdown controls.
- Emergency cooling controls.
- System restart controls.
- Sensor fault and recovery indicators.

### Main Dashboard

![Main Dashboard](docs/screenshots/01_Main_Dashboard_Normal.png)

### Individual Rack Dashboard

![Rack Dashboard](docs/screenshots/02_Rack1_Dashboard_Normal.png)

## 7. Predictive Risk Analytics

The system implements rule-based predictive analytics to identify
potential infrastructure failures using combinations of sensor readings.

| Risk | Detection principle |
|---|---|
| Equipment failure | Elevated temperature and vibration |
| Fire risk | Elevated smoke levels and temperature |
| Cooling failure | Elevated temperature and insufficient airflow |
| Sensor fault | Missing or invalid sensor measurements |

The analytics are deterministic and rule-based rather than a trained
machine learning model.

This approach provides transparent and explainable decision-making
suitable for demonstrating industrial monitoring and control concepts.

## 8. Automated Emergency Response

The system supports automated and manual emergency responses.

### Emergency Shutdown

Emergency shutdown functionality allows the simulated system to respond
to critical operating conditions across all five racks.

### Emergency Cooling

Emergency cooling functionality demonstrates coordinated cooling
responses to abnormal thermal and airflow conditions.

### System Recovery

Restart and recovery controls allow the simulated system to return
to normal operation following an emergency response.

All emergency responses are simulated. The project does not control
physical data centre equipment.

## 9. AWS Cloud Integration

Node-RED sends incident notifications to an Amazon API Gateway HTTP API
using authenticated HTTPS requests.

The cloud notification workflow is:

1. Node-RED identifies an alert or emergency event.
2. An authenticated HTTPS request is sent to API Gateway.
3. A custom Lambda authoriser validates the Bearer token.
4. The Alert Handler Lambda validates the incoming alert.
5. Amazon SNS distributes the notification by email.
6. Amazon CloudWatch records API and Lambda operational logs.

### Supported Cloud Notifications

- Predicted equipment failure.
- Fire risk detected.
- Cooling system failure.
- Emergency shutdown activated.
- Emergency cooling activated.
- Emergency cooling deactivated.
- Automatic cooling completed.

## 10. Security Implementation

Security controls implemented within the project include:

- HTTPS communication with AWS API Gateway.
- Custom Lambda-based Bearer token authentication.
- Timing-resistant token comparison using `hmac.compare_digest()`.
- Fail-closed authentication behaviour.
- Environment variable-based credential configuration.
- Alert type allowlisting.
- Alert severity validation.
- Rack and system identifier validation.
- Generic internal server error responses.
- Git exclusion rules for credentials and private configuration files.
- Redaction of sensitive information in publication evidence.

Actual authentication tokens and account-specific configuration values
are excluded from the public repository.

### MQTT Security Considerations

The demonstration uses a public MQTT broker with unencrypted MQTT
communication on port 1883.

Only simulated sensor data should be transmitted through this broker.

A production implementation would require authenticated MQTT over TLS,
private broker infrastructure and topic-level access controls.

## 11. Cloud Monitoring and Governance

Amazon CloudWatch provides operational visibility into the AWS
notification infrastructure.

Implemented monitoring and governance features include:

- Lambda execution logging.
- API Gateway access logging.
- Authentication response verification.
- CloudWatch log retention configured to 60 days.
- Project-specific AWS resource tagging.
- Tag-based AWS Resource Group for project organisation.

Resource tags include:

| Tag | Value |
|---|---|
| Project | SmartDataCentre |
| Environment | Demo |
| Purpose | Portfolio |

These controls support operational visibility, resource organisation
and lifecycle management.

## 12. Repository Structure

```text
smart-data-centre/
├── README.md
├── .env.example
├── .gitignore
├── requirements.txt
├── SmartDataCentre.py
├── SmartDataCentre_NodeRED_Flows.json
├── aws/
│   ├── alert_handler.py
│   └── authoriser.py
└── docs/
    ├── SmartDataCentre_Architecture.drawio
    ├── SmartDataCentre_Architecture.png
    └── screenshots/
```

## 13. Installation and Configuration

### Prerequisites

- Windows operating system.
- Python 3.11 or later.
- Node.js and Node-RED.
- Compatible Node-RED dashboard dependencies.
- Internet connectivity.
- AWS account for cloud notification functionality.

### Install Python Dependencies

From the project directory:

```bash
python -m pip install -r requirements.txt
```

### Configure Environment Variables

Refer to `.env.example` for the required configuration variables.

| Variable | Purpose |
|---|---|
| MQTT_BROKER | MQTT broker hostname |
| MQTT_PORT | MQTT broker port |
| MQTT_TOPIC | Sensor telemetry topic |
| AWS_ALERT_API_URL | Node-RED cloud notification endpoint |
| AWS_ALERT_TOKEN | Node-RED authentication token |
| AUTH_TOKEN | Lambda authoriser authentication token |
| SNS_TOPIC_ARN | Lambda notification destination |

Configure each variable within its respective runtime environment.

The Python simulator reads operating-system environment variables.
It does not automatically load a `.env` file.

The AWS notification token must match the token configured within
the Lambda authoriser.

Never commit actual credentials to GitHub.

### Import Node-RED Flows

1. Start Node-RED.
2. Open the Node-RED editor.
3. Import `SmartDataCentre_NodeRED_Flows.json`.
4. Install any required dashboard dependencies.
5. Configure the MQTT broker and topic.
6. Configure the AWS notification endpoint and authentication token
   if cloud integration is required.
7. Deploy the flows.

### Start the Python Simulator

```bash
python SmartDataCentre.py
```

The simulator generates sensor measurements and publishes them
to the configured MQTT topic.

## 14. Interactive Demonstration

The Python simulator supports keyboard-controlled demonstration events.

| Key | Function |
|---|---|
| 1–5 | Select server rack |
| E | Simulate equipment failure |
| F | Simulate fire risk |
| C | Simulate cooling failure |
| N | Resume normal simulation |
| Ctrl+C | Stop simulator |

Each controlled demonstration event generates ten successfully
published event readings before returning to normal simulation.

These controls allow repeatable demonstrations of risk detection,
automated responses and cloud notifications.

## 15. Testing and Verification

Functional testing was conducted across the sensor simulation,
dashboard, automated response and cloud integration components.

### Functional Testing

| Test | Result |
|---|---|
| Normal sensor monitoring | PASS |
| Individual rack monitoring | PASS |
| Equipment failure detection | PASS |
| Fire risk detection | PASS |
| Automated emergency shutdown | PASS |
| Cooling failure detection | PASS |
| Automated cooling response | PASS |
| Sensor fault detection | PASS |
| Sensor fault recovery | PASS |
| AWS SNS email notifications | PASS |
| CloudWatch Lambda logging | PASS |
| API Gateway access logging | PASS |

### API Authentication Testing

| Test | Expected | Actual | Result |
|---|---|---|---|
| Valid authenticated alert | HTTP 200 | HTTP 200 | PASS |
| Missing authentication | HTTP 401 | HTTP 401 | PASS |
| Invalid authentication format | HTTP 403 | HTTP 403 | PASS |
| Incorrect Bearer token | HTTP 403 | HTTP 403 | PASS |

All four planned API authentication tests passed.

These tests demonstrate the implemented authentication controls but
do not constitute a comprehensive penetration test.

## 16. Project Evidence

The following screenshots document the implementation and testing
of the Smart Data Centre system.

| No. | Evidence |
|---|---|
| 01 | [Main dashboard – normal operation](docs/screenshots/01_Main_Dashboard_Normal.png) |
| 02 | [Rack 1 dashboard – normal operation](docs/screenshots/02_Rack1_Dashboard_Normal.png) |
| 03 | [Rack 4 equipment failure](docs/screenshots/03_Rack4_Equipment_Failure.png) |
| 04 | [Main dashboard equipment failure](docs/screenshots/04_Main_Dashboard_Equipment_Failure.png) |
| 05 | [AWS equipment failure notification](docs/screenshots/05_AWS_Equipment_Failure_Email.png) |
| 06 | [Rack 3 fire detection](docs/screenshots/06_Rack3_Fire_Detection.png) |
| 07 | [Automatic emergency shutdown](docs/screenshots/07_Main_Dashboard_Automatic_ESD.png) |
| 08 | [AWS fire risk notification](docs/screenshots/08_AWS_Fire_Risk_Email.png) |
| 09 | [AWS emergency shutdown notification](docs/screenshots/09_AWS_Automatic_ESD_Email.png) |
| 10 | [Automatic cooling response](docs/screenshots/10_Main_Dashboard_Automatic_Cooling.png) |
| 11 | [AWS cooling failure notification](docs/screenshots/11_AWS_Cooling_Failure_Email.png) |
| 12 | [AWS cooling completion notification](docs/screenshots/12_AWS_Automatic_Cooling_Completed_Email.png) |
| 13 | [Rack 2 sensor validation fault](docs/screenshots/13_Rack2_Sensor_Validation_Fault.png) |
| 14 | [Sensor fault recovery](docs/screenshots/14_Sensor_Fault_Recovery_Dashboard.png) |
| 15 | [CloudWatch Lambda execution](docs/screenshots/15_CloudWatch_Lambda_Execution.png) |
| 16 | [API Gateway access logs](docs/screenshots/16_CloudWatch_API_Gateway_Access_Logs.png) |
| 17 | [Missing authentication rejection](docs/screenshots/17_API_Authentication_Rejection.png) |
| 18 | [Invalid authentication format rejection](docs/screenshots/18_API_Invalid_Authentication_Rejection.png) |
| 19 | [CloudWatch log retention](docs/screenshots/19_CloudWatch_Log_Retention.png) |
| 20 | [AWS Resource Group](docs/screenshots/20_AWS_Resource_Group.png) |
| 21 | [Incorrect Bearer token rejection](docs/screenshots/21_API_Invalid_Bearer_Token.png) |

## 17. Technical Challenges and Solutions

| Challenge | Solution |
|---|---|
| MQTT connectivity restrictions | Network and firewall troubleshooting |
| Multiple rack data streams | Rack-specific message routing |
| Cross-rack dashboard interference | Dedicated rack processing and routing |
| Invalid sensor measurements | Input validation and fault indicators |
| Repeated cooling activation | State-based control logic |
| Secure cloud notification delivery | HTTPS and custom Lambda authentication |
| Cloud resource organisation | Project-specific tagging and Resource Groups |
| Sensitive configuration exposure | Environment variables and Git exclusion rules |

## 18. Limitations and Future Improvements

This project is a functional simulation and is not intended for
production or safety-critical infrastructure control.

Potential future enhancements include:

- Private, authenticated MQTT infrastructure with TLS.
- AWS IoT Core integration.
- Persistent sensor telemetry storage.
- Historical cloud-based analytics.
- Machine learning-based predictive maintenance.
- AWS Secrets Manager integration.
- Automated credential rotation.
- More granular API authentication and authorisation.
- Stronger cloud-side sensor and rack identifier validation.
- Automated infrastructure deployment using Infrastructure as Code.
- Automated unit and integration testing.
- Cross-platform simulator support.
- Higher MQTT Quality of Service where delivery guarantees are required.

## 19. Demonstrated Technical Skills

This project demonstrates practical experience in:

- Cloud architecture and serverless integration.
- AWS security and API authentication.
- Internet of Things and Cyber-Physical Systems.
- Event-driven architecture.
- Python programming.
- MQTT communication.
- Node-RED development.
- Data validation and anomaly detection.
- Operational dashboard development.
- Automated incident response.
- Cloud monitoring and logging.
- Network troubleshooting.
- Technical documentation.
- Git-based version control.

## 20. Conclusion

The Smart Data Centre Monitoring & Control System demonstrates the
integration of simulated operational infrastructure with real-time
monitoring, rule-based predictive analytics, automated control logic
and secure AWS cloud notification services.

The project provides a practical demonstration of cloud computing,
IoT integration, infrastructure monitoring, cybersecurity awareness
and system reliability engineering.

## 21. Professional Project Report

A detailed technical case study covering the system architecture,
implementation, security controls, testing results, technical
challenges and future improvements is available below.

[Download Smart Data Centre Case Study (PDF)](reports/Smart-Data-Centre-Case-Study.pdf)

## Author

Nicholas

Diploma of Applied Technologies

AWS Certified Cloud Practitioner

AWS Certified Solutions Architect – Associate

Developed for educational and professional portfolio purposes.
