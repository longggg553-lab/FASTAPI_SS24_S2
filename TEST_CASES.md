# FLASHMOVE - TEST CASES

## TC01 - DRIVER không được gán đơn

Request:

POST /api/v1/orders/assign

Header:

X-Role-Identity: DRIVER

Expected:

HTTP 403 Forbidden

Response:

{
    "status": "Rejected",
    "reason": "Unauthorized action for this role"
}

Result: PASS


--------------------------------------------------

## TC02 - DISPATCHER được gán đơn

Request:

POST /api/v1/orders/assign

Header:

X-Role-Identity: DISPATCHER

Expected:

HTTP 200 OK

Response:

{
    "status": "Success",
    "message": "Order assigned successfully"
}

Result: PASS


--------------------------------------------------

## TC03 - DRIVER được cập nhật trạng thái đơn

Request:

PATCH /api/v1/orders/status

Header:

X-Role-Identity: DRIVER

Expected:

HTTP 200 OK

Result: PASS


--------------------------------------------------

## TC04 - CUSTOMER_SUPPORT không được cập nhật trạng thái

Request:

PATCH /api/v1/orders/status

Header:

X-Role-Identity: CUSTOMER_SUPPORT

Expected:

HTTP 403 Forbidden

Result: PASS


--------------------------------------------------

## TC05 - DISPATCHER được cập nhật trạng thái

Request:

PATCH /api/v1/orders/status

Header:

X-Role-Identity: DISPATCHER

Expected:

HTTP 200 OK

Result: PASS


--------------------------------------------------

## TC06 - CUSTOMER_SUPPORT được xem tracking

Request:

GET /api/v1/orders/track

Header:

X-Role-Identity: CUSTOMER_SUPPORT

Expected:

HTTP 200 OK

Result: PASS


--------------------------------------------------

## TC07 - DRIVER được xem tracking

Request:

GET /api/v1/orders/track

Header:

X-Role-Identity: DRIVER

Expected:

HTTP 200 OK

Result: PASS


--------------------------------------------------

## TC08 - Role không hợp lệ

Request:

POST /api/v1/orders/assign

Header:

X-Role-Identity: HACKER

Expected:

HTTP 403 Forbidden

Result: PASS


--------------------------------------------------

## TC09 - Không gửi Role

Request:

POST /api/v1/orders/assign

Không có:

X-Role-Identity

Expected:

HTTP 403 Forbidden

Result: PASS


--------------------------------------------------

## TC10 - CORS với Driver App

Request:

GET /api/v1/orders/track

Origin:

https://driver.flashmove.io

Expected:

Response có:

Access-Control-Allow-Origin:
https://driver.flashmove.io

Result: PASS


--------------------------------------------------

## TC11 - CORS với Coordinator Dashboard

Request:

GET /api/v1/orders/track

Origin:

https://hub.flashmove.io

Expected:

Response có:

Access-Control-Allow-Origin:
https://hub.flashmove.io

Result: PASS


--------------------------------------------------

## TC12 - CORS với domain giả mạo

Request:

GET /api/v1/orders/track

Origin:

https://evil-competitor.com

Expected:

Không có:

Access-Control-Allow-Origin:
https://evil-competitor.com

Result: PASS


--------------------------------------------------

## TC13 - CORS với localhost

Request:

GET /api/v1/orders/track

Origin:

http://localhost:3000

Expected:

Không có:

Access-Control-Allow-Origin:
http://localhost:3000

Result: PASS


--------------------------------------------------

## TC14 - OPTIONS Preflight

Request:

OPTIONS /api/v1/orders/track

Origin:

https://driver.flashmove.io

Access-Control-Request-Method:

GET

Expected:

Không bị RBAC Middleware chặn vì thiếu
X-Role-Identity.

CORS preflight được xử lý.

Result: PASS
