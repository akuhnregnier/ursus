# Passwords and API tokens

## Rules

### A password change ends sessions but not API tokens

However a password is changed or reset, session tokens issued before the change are refused.
API tokens stay valid and are revoked one by one.

Why: Changing the password is how people evict someone from their account; ending API tokens too would break their integrations at every change.

### Sessions from before a password change are refused

A session token issued before the change, or carrying no issue time, answers 401.
A token issued within the same second still works.

### Reset mail is prepared after the answer

A failure while making the token or sending the reset mail is only written to the log.
With SMTP not enabled the token is still created, replacing earlier ones, and nothing is sent.

Why: Response time and status must not reveal whether the address belongs to an account.

### API token calls

Creating, listing, using and deleting long-lived API tokens.

#### Creating an API token

POST /api/users/api-tokens takes a name and an optional integrationId (default generic) and answers 201 with id, name, creation time and the secret.
Names need not be unique and have no length limit, and the number of tokens per user is not limited.

#### API tokens are listed with the own profile

Besides the name, each token listed in the own profile carries its id and creation time, which is what a caller needs to delete it.
Expired tokens are not removed automatically.

#### Deleting an API token

DELETE /api/users/api-tokens/{id} answers with the deleted token's name.
An unknown id answers 404, and being an administrator does not allow deleting another user's token.

#### An API token has its owner's current rights

Each request with an API token is checked against the stored token and then acts with the owner's present group, household and permissions, so the token keeps working after the owner is moved.

#### An API token can manage API tokens

A request signed with an API token is treated as its owner, so it can create further tokens and delete existing ones.

### Password change and recovery calls

Changing a password, asking for a reset link, redeeming it and the command line tools for operators.

#### Changing the password

PUT /api/users/password takes currentPassword and newPassword.
A wrong current password answers 400 with a message in the caller's language; an LDAP account gets 400 before the password is looked at.

#### A password change also ends the caller's own session

The call that changes the password returns no new token, so the session that made it is refused afterwards like every other one.

#### What the reset link looks like

The mail links to BASE_URL/reset-password/?token=… and is written in the language of the request's Accept-Language header.
It goes to the address as it was typed in the request.

#### What the reset call checks

POST /api/users/reset-password requires token, email, password and passwordConfirm, but only the token and password are used: the email is not compared with the account and the two passwords are not compared by the server.

#### A reset does not release a lock

Setting a new password with a reset token or with PUT /api/users/password leaves the failed count and the lock as they are, so a locked account still answers 423.

#### Old reset tokens are purged daily

A daily task deletes reset tokens older than PASSWORD_RESET_TOKEN_TIME.
An expired token is already refused before the task removes it.

#### The administrator's reset token call

POST /api/admin/users/password-reset-token takes an email and answers 201 with the token, without sending mail.
It replaces the account's earlier reset tokens, and for an unknown address or an LDAP account it answers 500.

#### Operators can set a password from the command line

A script on the server finds an account by email, asks for the new password twice and sets it, which ends the account's sessions.
For an externally authenticated account it offers to switch the account back to Mealie sign-in.

### Forgot and reset password pages

The two pages of the web app for asking for a reset link and setting a new password with it.

#### Asking for a reset link

The forgot-password page takes an email address, which must look like one.
On success it says "Email Sent" and returns to the login page; otherwise it says "Error Sending Email" and stays.

#### Setting the new password

The reset page asks for the email, the new password and its confirmation; opened without a token in the address, its button is disabled and reads "Token Required".
Success says "Password updated" and leads to the login page.

#### A dead reset link offers a new one

When the server answers 400, the reset page says the link expired or is not valid and shows a button to the forgot-password page.
Other failures show a general error without it.
