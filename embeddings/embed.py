import uuid

async def process_files(files):
    job_id = str(uuid.uuid4())
    print(f"Processando {len(files)} ficheiros no job {job_id}")
    return job_id
