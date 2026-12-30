# Update a vector layer by adding new data to existing data.
# Try on sandbox.nextgis.com
# Prerequisites: 
# - install tusclient 'pip install tusclient'
# - existing layer ID, create a layer with sample data first
# Read more: 
# - https://sandbox.nextgis.com/doc/api#/FileUpload/post_api_component_file_upload_
# - https://sandbox.nextgis.com/doc/api#/Resource/post_api_resource_

from tusclient.client import TusClient
from urllib.parse import urljoin
import requests

ngw_host = 'https://sandbox.nextgis.com'
auth = ('administrator','demodemo')
update_data = 'updatedata_3857.gpkg'
resource_id = 9508

def upload_file(filename, ngw_host, auth):
        tus_upload_path = '/api/component/file_upload/'
        chunk_size = 4*2**20

        tus_client = TusClient(urljoin(ngw_host, tus_upload_path))
        uploader = tus_client.uploader(filename, metadata=dict(meta='data'), chunk_size=chunk_size)
        uploader.upload()
        furl = uploader.url

        response = requests.get(furl, auth=auth, json=True)
        response.raise_for_status()

        upload_meta = response.json()

        return upload_meta

def update_layer(upload_meta, resource_id):
    vector_layer = {
        "source": upload_meta,
        "keep": True,
    }

    resource = {"vector_layer": vector_layer}

    url = f"{ngw_host}/api/resource/{resource_id}"
    response = requests.put(url, json=resource, auth=auth)
    response.raise_for_status()

    print(f"Vector layer {resource_id} updated successfully.")
    return resource_id

if __name__ == '__main__':

    upload_meta = upload_file(update_data,ngw_host,auth)
    layer_id = update_layer(upload_meta,resource_id)
    