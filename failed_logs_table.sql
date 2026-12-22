Create Table failed_logins(
  id Integer PRIMARY KEY AUTO_INCREMENT,
  logged_at DATETIME,
  username VARCHAR(50)
  ip VARCHAR(45)
  is_invalid_user BOOLEAN
  );

