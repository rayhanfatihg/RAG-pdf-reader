import datetime
import logging
import os
import uuid

import inngest
import inngest.fast_api
from dotenv import load_dotenv
from fastapi import FastAPI
from inngest import Event
from inngest.experimental import ai

load_dotenv()

inngest_client = inngest.Inngest(
    app_id="rag_app",
    logger=logging.getLogger("uvicorn"),
    is_production=False,
    serializer=inngest.PydanticSerializer()
)

@inngest_client.create_function(
    fn_id="RAG PDF",
    trigger=inngest.TriggerEvent(event="rag/ingest_pdf")
)

async def rag_pdf(ctx: inngest.Context, event: Event):
    return(f"Helloworld! This is a RAG PDF function. Event ID: {event.id}, Event Name: {event.name}, Event Data: {event.data}")

app = FastAPI()

inngest.fast_api.serve(app, inngest_client, functions=[rag_pdf])
