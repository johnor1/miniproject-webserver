# Ansible Web Visitor Counter
This project automates the deployment of a website visitor counter application using Ansible on UpCloud VPS.
 
The deployment installs and configures:
- Apache HTTP Server
- Python Flask
- mod_wsgi
- PostgreSQL
- UFW Firewall

The application stores visitor counter data in a PostgreSQL database and serves the web application through Apache and mod_wsgi.
 
## Installation Guide

Clone this project to your control node with <i>git clone https://github.com/johnor1/miniproject-webserver/</i>. Control node needs ansible installed. Control and managed nodes needs to have SSH connection.
Managed nodes needs to have user with sudo rights and control node public ssh key in ~/.ssh/authorized_keys.
To run Ansible, go to <i>ansible-web</i> folder and run command <i>ansible-playbook -K -k site.yml</i>. -K flag is needed if managed node sudo user needs to use password. -k is needed if ssh connection needs password. If those are passwordless, then those flags are not needed. After that your managed nodes have Apache, Flask, mod_wsgi, PostgreSQL and UFW firewall installed and running. http://localhost opens user counter on web browser. That can also be tested with <i>curl localhost</i> on terminal.

## Project Structure

![project_structure](screenshots/ansible_and_roles.png)

## Automated Deployment

The screenshot below shows the successful execution of the Ansible playbook on a clean Debian server. Ansible installs and configures Apache, mod_wsgi, Python Flask, PostgreSQL and firewall settings automatically.

![playbook](screenshots/playbook_vm.png)

## Outcome

Visitor counter application running on the deployed server.

![visitorcounterbrowser](screenshots/visitor.png)




## Project Demo
https://www.youtube.com/watch?v=jbf72l2__NI



## Authors
This project was developed as part of the Server Management course by:
- Johanna Nordlund
- Aleksi Partanen
