import os
import logging
import boto3
from io import BytesIO
from PIL import Image

# Configuração do logger
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Cliente S3
s3 = boto3.client('s3')

# Tamanho padrão do thumbnail (tupla de inteiros)
THUMBNAIL_SIZE = (300, 300)  # largura x altura

def create_thumbnail(image_bytes, size=THUMBNAIL_SIZE):
    """
    Cria um thumbnail a partir de bytes de imagem.
    Retorna um BytesIO e o formato da imagem (string em minúsculas).
    Compatível com Pillow >= 10.
    """
    with Image.open(BytesIO(image_bytes)) as img:
        # Cria thumbnail mantendo proporção
        img.thumbnail(size, Image.Resampling.LANCZOS)
        out_buffer = BytesIO()
        img.save(out_buffer, format=img.format or 'JPEG')
        out_buffer.seek(0)
        return out_buffer, (img.format or 'JPEG').lower()

def lambda_handler(event, context):
    """
    Lambda handler para processar eventos S3.
    Cria thumbnails de imagens enviadas para o bucket.
    Salva em thumbnails/<original_key>.
    """
    logger.info("Evento recebido: %s", event)

    for record in event.get('Records', []):
        try:
            s3_info = record.get('s3', {})
            bucket = s3_info.get('bucket', {}).get('name')
            key = s3_info.get('object', {}).get('key')
            if not bucket or not key:
                logger.warning("Registro sem bucket/key válido, pulando.")
                continue

            # Ignora arquivos que já estão em thumbnails/
            if key.startswith('thumbnails/'):
                logger.info("Arquivo já em thumbnails/, pulando: %s", key)
                continue

            logger.info("Baixando %s/%s", bucket, key)
            resp = s3.get_object(Bucket=bucket, Key=key)
            body = resp['Body'].read()

            thumb_buffer, fmt = create_thumbnail(body)
            thumb_key = f"thumbnails/{key}"

            content_type = f"image/{fmt}" if fmt else 'image/jpeg'
            logger.info("Enviando thumbnail para %s/%s", bucket, thumb_key)
            s3.put_object(Bucket=bucket, Key=thumb_key, Body=thumb_buffer, ContentType=content_type)
            logger.info("Thumbnail criado com sucesso: %s", thumb_key)

        except Exception as e:
            logger.exception("Erro ao processar objeto: %s", e)
            # Opcional: rethrow para que Lambda marque erro ou continuar para próximo registro
            # raise e

    return {
        "statusCode": 200,
        "body": "Processamento concluído"
    }
