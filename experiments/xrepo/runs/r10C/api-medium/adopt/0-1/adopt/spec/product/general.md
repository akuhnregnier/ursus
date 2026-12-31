# The product as a whole

## Rules

### There are users and superusers

Every account is either a regular user or a superuser.
Superusers manage accounts and may see, change and delete what others own.
A change of this right counts from the account's next request.

### Using the product needs a signed-in account

A request is refused unless it comes with a valid sign-in of an account that still exists and is active.
Open to everybody are: creating one's own account, signing in, asking for and using a password reset link, the check whether the server is up, the description of the programming interface, and the pages of the web app itself.
In development, creating accounts through the development shortcut is open too.

### Other programs use the same interface as the web app

Everything the server offers for accounts, sign-in and items is reachable below the address `/api/v1`.
Its description and its interactive documentation pages are public, also in a deployment.

### Browsers admit only the web app's address

A web page from another address than the server's own can read the server's answers only if it comes from the configured address of the web app.
