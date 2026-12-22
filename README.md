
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


real_auth.log

<img width="1216" height="380" alt="Screenshot From 2026-12-22 12-07-51" src="https://github.com/user-attachments/assets/4cb4c8fa-271b-440d-b27c-e11b42782add" />


loader_log

<img width="1216" height="380" alt="Screenshot From 2026-12-22 12-07-51" src="https://github.com/user-attachments/assets/71fadcdd-df6f-46e9-8603-3c73b86418fd" />


