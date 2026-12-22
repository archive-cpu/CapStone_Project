# CapStone_Project
The final project of my CS50 coursework, consisting of SQL, Python and Linux

The purpose of my program is to monitor failed SSH logins through logs. 
Python would find the failed login information and save it in a MariaDB database which allows us to investigate login attempts for people trying to access unauthorised information


The Sequence would start with the user creating a second user account and then attempting to ssh into it. 

E.g. ssh tester@127.0.0.1
password failed 

In a second terminal 
sudo cp /var/log/auth.log ~/loganalyzer/real_auth.log && sudo chown "$USER":"$USER" ~/loganalyzer/real_auth.log 

should come up with no errors 

then run python3 loader_sample.py 

and log in Mariadb 

