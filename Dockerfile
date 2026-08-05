FROM python
WORKDIR /myapp
COPY req.txt .
RUN pip install -r req.txt 
COPY . .
CMD ["python","app.py"]
