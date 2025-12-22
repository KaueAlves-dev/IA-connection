import boto3
from aws_lambda_powertools.logging import Logger
import os

logger = Logger()

class AICaller():

  def __init__(self):
    self.client = boto3.client("comprehend", region_name="us-east-1")

  def send_ia_sentiment(self, text: str):
    try:
      response = self.client.detect_sentiment(Text=text, LanguageCode= "pt")
      logger.info(response)

      return response
    
    except Exception as e:
      logger.info('Não foi possivel entender o sentimento na mensagem', e)

  def send_ia_key_phrases(self, text: str):
    try:
      response = self.client.detect_key_phrases(Text=text, LanguageCode= "pt")
      logger.info(response)

      return response
    
    except Exception as e:
      logger.info('Não foi possivel entender o sentimento na mensagem', e)

      
class SQSCaller():
  def __init__(self):
    self.client = boto3.client('sqs', region= 'us-east-q')


  def send_message(self, payload):
    try:
      response = self.client.send_message(QueueUrl=os.environ["SQS_URL"],
                                          MessageBody=payload) 

      logger.info(response) 
      return response

    except Exception as e:
      logger.info('Erro ao enviar mensagem para a fila SQS', e)