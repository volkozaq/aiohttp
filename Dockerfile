FROM library/python:3.13-slim

COPY ./requirements.txt ./requirements.txt


RUN pip3 install -r requirements.txt

COPY . .


EXPOSE 8080

CMD ["python3", "-u", "server.py", "--host", "0.0.0.0", "--port", "8080"]