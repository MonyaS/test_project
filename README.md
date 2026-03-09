
# Test project

Django project for monitoring a pricef for certain products


## Deployment

To deploy this project run

```bash
  git clone https://github.com/MonyaS/test_project
```

```bash
  cd test_project
```
```bash
  docker-compose up --build
  
```
## API Reference

#### Login

```http
POST /auth/login
```


```bash
curl --location 'http://localhost:8000/auth/login' \
--header 'Content-Type: application/json' \
--data-raw '{
    "email": "test_email@gmail.com",
    "password": "123qwerty"
}'
```
#### List of users products 

```http
GET /api/product/product_list
```


```bash
curl --location --request GET 'http://localhost:8000/api/product/product_list?sort_by=avg_price&order=desc' \
--header 'Authorization: Bearer {{access}}' \
--header 'Content-Type: application/json' \
--header 'Cookie: csrftoken={{csrftoken}}; sessionid={{sessionid}}' \

```

```
#### Get one product

```http
GET /api/product/product_info/5
```


```bash
curl --location --request GET 'http://localhost:8000/api/product/product_info/5' \
--header 'Authorization: Bearer {{access}}' \
--header 'Content-Type: application/json' \
--header 'Cookie: csrftoken={{csrftoken}}; sessionid={{sessionid}}' \

```
#### Price history for one product
```http
GET /api/product/product_price_history/12?search_timedelta=5
```


```bash
curl --location --request GET 'http://localhost:8000/api/product/product_price_history/12?search_timedelta=5' \
--header 'Authorization: Bearer {{access}}' \
--header 'Content-Type: application/json' \
--header 'Cookie: csrftoken={{csrftoken}}; sessionid={{sessionid}}' \

```
#### Create a notification 
```http
GET /api/notifications/create/1
```


```bash
curl --location --request GET 'http://localhost:8000/api/notifications/create/1' \
--header 'Authorization: Bearer {{access}}' \
--header 'Content-Type: application/json' \
--header 'Cookie: csrftoken={{csrftoken}}; sessionid={{sessionid}}' \
--data '{
    "tracking_price": 28.00
}'
```