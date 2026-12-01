#!/bin/bash
sudo systemctl stop ufw postgresql apache2
sudo apt-get purge ufw postgresql postgresql-17 apache2 libapache2-mod-wsgi-py3 python3-flask python3-psycopg2 -y
sudo apt autoremove
