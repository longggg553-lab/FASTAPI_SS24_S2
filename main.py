from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse


app = FastAPI(
    title="FlashMove Delivery API",
    version="1.0.0",
)


# =========================================================
# CORS CONFIGURATION
# =========================================================

ALLOWED_ORIGINS = [
    "https://driver.flashmove.io",
    "https://hub.flashmove.io",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=[
        "GET",
        "POST",
        "PATCH",
    ],
    allow_headers=[
        "Content-Type",
        "X-Role-Identity",
    ],
)


# =========================================================
# RBAC CONFIGURATION
# =========================================================

ROLES = {
    "DISPATCHER",
    "DRIVER",
    "CUSTOMER_SUPPORT",
}


# Quyền của từng API endpoint
PROTECTED_ROUTES = {
    ("POST", "/api/v1/orders/assign"): {
        "DISPATCHER",
    },

    ("PATCH", "/api/v1/orders/status"): {
        "DISPATCHER",
        "DRIVER",
    },

    ("GET", "/api/v1/orders/track"): {
        "DISPATCHER",
        "DRIVER",
        "CUSTOMER_SUPPORT",
    },
}


# =========================================================
# CUSTOM RBAC MIDDLEWARE
# =========================================================

@app.middleware("http")
async def role_middleware(
    request: Request,
    call_next,
):
    method = request.method
    path = request.url.path

    # -----------------------------------------------------
    # OPTIONS là CORS preflight.
    # Không yêu cầu X-Role-Identity.
    # -----------------------------------------------------
    if method == "OPTIONS":
        return await call_next(request)

    # -----------------------------------------------------
    # Kiểm tra endpoint có nằm trong danh sách bảo vệ không
    # -----------------------------------------------------
    allowed_roles = PROTECTED_ROUTES.get(
        (method, path)
    )

    # Không nằm trong danh sách RBAC
    # => cho request đi tiếp
    if allowed_roles is None:
        return await call_next(request)

    # -----------------------------------------------------
    # Lấy role từ Header
    # -----------------------------------------------------
    role = request.headers.get(
        "X-Role-Identity"
    )

    # Không có role hoặc role không hợp lệ
    if role is None or role not in ROLES:
        return JSONResponse(
            status_code=403,
            content={
                "status": "Rejected",
                "reason": "Unauthorized action for this role",
            },
        )

    # -----------------------------------------------------
    # Kiểm tra quyền truy cập
    # -----------------------------------------------------
    if role not in allowed_roles:
        return JSONResponse(
            status_code=403,
            content={
                "status": "Rejected",
                "reason": "Unauthorized action for this role",
            },
        )

    # -----------------------------------------------------
    # Được phép => tiếp tục đến endpoint
    # -----------------------------------------------------
    return await call_next(request)


# =========================================================
# API 1 - ASSIGN ORDER
# =========================================================

@app.post("/api/v1/orders/assign")
def assign_order():
    return {
        "status": "Success",
        "message": "Order assigned successfully",
    }


# =========================================================
# API 2 - UPDATE ORDER STATUS
# =========================================================

@app.patch("/api/v1/orders/status")
def update_order_status():
    return {
        "status": "Success",
        "message": "Order status updated successfully",
    }


# =========================================================
# API 3 - TRACK ORDER
# =========================================================

@app.get("/api/v1/orders/track")
def track_order():
    return {
        "status": "Success",
        "order_status": "In Transit",
        "message": "Order tracking information",
    }


# =========================================================
# HEALTH CHECK
# =========================================================

@app.get("/health")
def health():
    return {
        "status": "UP"
    }
