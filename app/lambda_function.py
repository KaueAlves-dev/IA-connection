import boto3
from aws_lambda_powertools.logging import Logger
from integrations.integrations import AICaller


logger = Logger()
def lambda_handler(event, context):

  logger.info(f'iniciando envio para IA event: {event}')
  if 'Records' in event:
    records_body = event['Records'][0]['body']
    integrations = AICaller()
    response = integrations.send_ia_sentiment(records_body)
    logger.info(f'Retorno da IA: {response}')


    
    
  