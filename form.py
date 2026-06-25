from flask_wtf import FlaskForm
from wtforms import StringField , PasswordField , SubmitField
from wtforms.validators import Email , DataRequired ,Length



class reg (FlaskForm):
    name=StringField("NAME ",validators=[DataRequired()])
    email=StringField("EMAIL",validators=[DataRequired(),Email()])
    password=PasswordField("password",validators=[DataRequired(),Length(min=5)])
    submit=SubmitField("submit")
