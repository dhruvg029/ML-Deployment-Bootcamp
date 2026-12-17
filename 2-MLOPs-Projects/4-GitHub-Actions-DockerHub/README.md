## This project shows how to work with GitHub actions 

For adding secrets like DOCKER_USERNAME and DOCKER_PASSWORD, login to the DockerHub and get the credentials:
- Username: dhruvvii
- Password: Copy the personal access token you create from `DockerHub login > Account Settings > Create token > Generate new token`.

---

For adding secrets in a GitHub repository, go to `Settings > Secrets and Variables > Actions > Add new secret`. 
- Add name as DOCKER_USERNAME and insert your dockerhub username.
- Add name as DOCKER_PASSWORD and insert your token you fetched.
