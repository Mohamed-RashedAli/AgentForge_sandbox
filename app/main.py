from fastapi import FastAPI
from app.auth.router import router as auth_router
from app.auth.signin import router as signin_router
from app.users.router import router as users_router
from app.products.router import router as products_router
from app.cart.router import router as cart_router
from app.cart.update_router import router as update_cart_router
from app.cart.delete_router import router as delete_cart_router
from app.cart.get_router import router as get_cart_router
from app.auth.middleware import AuthMiddleware

app = FastAPI()
app.add_middleware(AuthMiddleware)
app.include_router(auth_router)
app.include_router(signin_router)
app.include_router(users_router)
app.include_router(products_router)
app.include_router(cart_router)
app.include_router(update_cart_router)
app.include_router(delete_cart_router)
app.include_router(get_cart_router)
