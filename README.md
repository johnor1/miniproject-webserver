# Ansible Web Visitor Counter
This project automates the deployment of a website visitor counter application using Ansible on UpCloud VPS.
 
The deployment installs and configures:
- Apache HTTP Server
- Python Flask
- mod_wsgi
- PostgreSQL
- UFW Firewall

The application stores visitor counter data in a PostgreSQL database and serves the web application through Apache and mod_wsgi.
 
## Project Structure

   .
   ├── ansible.cfg
   ├── group_vars
   │   └── all.yml
   ├── hosts.ini
   ├── roles
   │   ├── firewall
   │   │   ├── handlers
   │   │   │   └── main.yml
   │   │   └── tasks
   │   │       └── main.yml
   │   ├── postgresql
   │   │   ├── handlers
   │   │   │   └── main.yml
   │   │   └── tasks
   │   │       └── main.yml
   │   └── webserver
   │       ├── files
   │       │   ├── ansible-web.conf
   │       │   ├── ansible-web.wsgi
   │       │   └── app.py
   │       ├── handlers
   │       │   └── main.yml
   │       └── tasks
   │           └── main.yml
   └── site.yml


