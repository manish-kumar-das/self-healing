# Self-Healing Infrastructure

This project demonstrates a self-healing infrastructure using **Prometheus**, **Alertmanager**, **Ansible**, and a custom **Python Webhook**.

## Architecture Overview
1. **Prometheus & Blackbox Exporter:** Monitors the health of a target container (NGINX) by sending HTTP probes.
2. **Alertmanager:** Receives alerts from Prometheus when the NGINX container goes down and routes them to a custom webhook.
3. **Python Webhook (Flask):** Listens for incoming POST requests from Alertmanager. When an alert is received, it triggers an Ansible Playbook.
4. **Ansible Playbook:** Executes Docker commands to automatically restart the NGINX container, effectively "healing" the infrastructure without human intervention.

## Prerequisites
- Docker and Docker Compose
- Python 3
- Ansible

## Setup & Installation

1. **Start the Monitoring Stack**
   Start Prometheus, Alertmanager, Node Exporter, and Blackbox Exporter in the background:
   ```bash
   docker compose up -d
   ```

2. **Start the Webhook Listener**
   Activate the Python virtual environment and run the Flask webhook:
   ```bash
   source venv/bin/activate
   pip install flask
   python3 webhook.py
   ```

3. **Start the Target Application (NGINX)**
   Launch the web server that will be monitored:
   ```bash
   docker run -d -p 80:80 --name nginx nginx
   ```

## Simulating a Failure (Demo)
To see the self-healing in action:
1. Forcefully stop the NGINX server:
   ```bash
   docker stop nginx
   ```
2. View Prometheus Alerts at `http://localhost:9090/alerts`. The `NginxDown` rule will begin firing.
3. Watch the Webhook terminal output. You will see the Alertmanager payload arrive.
4. The Ansible playbook will automatically execute. Run `docker ps` to verify that the NGINX container has been automatically restarted!

## Files Structure
- `docker-compose.yml`: Defines the monitoring stack containers.
- `prometheus.yml` & `alert.rules.yml`: Configuration and alerting rules for Prometheus.
- `alertmanager.yml`: Alertmanager routing configuration.
- `webhook.py`: The Python Flask app that acts as the bridge between Alertmanager and Ansible.
- `restart_nginx.yml`: The Ansible playbook that repairs the service.
- `hosts`: Local Ansible inventory.
