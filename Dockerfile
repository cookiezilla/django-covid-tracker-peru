FROM python:3.9

RUN mkdir /app
WORKDIR /app

ADD Pipfile /app
ADD Pipfile.lock /app
ADD covid_dashboard/ /app

RUN pip install pipenv==2018.11.26
RUN pipenv install --skip-lock --system
RUN python manage.py collectstatic

#ADD https://github.com/ufoscout/docker-compose-wait/releases/download/2.2.1/wait /wait
#RUN chmod +x /wait

EXPOSE 80
#CMD /wait && python manage.py migrate && gunicorn -c gunicorn.conf.py alsi_intranet.wsgi
CMD python manage.py migrate && gunicorn -c gunicorn.conf.py config.wsgi