from fastapi import APIRouter,HTTPException,Depends,status
from module import Users,Response,Login
from sqlalchemy.orm import Session
from sqlalchemy import text
from database import get_db,User
from passlib.context import CryptContext
from starlette import status
from datetime import datetime,timedelta
from jose import jwt, JWTError
from fastapi.security import OAuth2PasswordBearer
router = APIRouter()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")
pwd_context=CryptContext(schemes=['bcrypt'],deprecated='auto')

def encrypt_password(plain_password: str) -> str:
    return pwd_context.hash(plain_password)

def verify_password(plain_password: str, hashed_password: str):
    return pwd_context.verify(plain_password, hashed_password)

ACCESS_TOKEN_EXPIRE_MINUTES = 30
ALGORITHM = "HS256"
SECRET_KEY = "MYSECRETKEY"
def create_token(email:str):
    exp = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    payload = {'username':email,'exp':exp}
    return jwt.encode(payload,SECRET_KEY,algorithm=ALGORITHM)
def verify_token(token: str=Depends(oauth2_scheme)):
    try:
        payload=jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        email=payload.get('username')
        if email is None:
            raise HTTPException(status_code=401,detail='invalid token')
        return email
    except JWTError:
        raise HTTPException(status_code=401,detail='token is expired')

@router.post("/register",response_model=Response)
async def register(users: Users, db: Session = Depends(get_db)):
    db_user=User(name=users.name,email=users.email,password=encrypt_password(users.password),phone=users.phone,country=users.country)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user
@router.post('/')
def details():
    return {'message':'welcome user'}
@router.post("/login")
async def login(log:Login,db:Session = Depends(get_db)):
    data=db.query(User).filter(User.email==log.email).first()
    if not data :
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Incorrect email")
    if not verify_password(log.password, data.password):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Incorrect password")
    token=create_token(log.email)
    return {'message':'Login Successful','token':token}
@router.get('/dashboard')
def dashboard(token:str=Depends(verify_token)):
    return {'message':'welcome user','token':token}