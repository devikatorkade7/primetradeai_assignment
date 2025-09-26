from rest_framework.views import exception_handler

def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)
    if response is None:
        return response

    # Normalize response format
    data = {
        "status": "error",
        "message": None,
        "errors": None
    }

    # DRF often places a 'detail' or a dict of field errors
    if isinstance(response.data, dict):
        if 'detail' in response.data:
            data['message'] = response.data.get('detail')
            data['errors'] = {}
        else:
            data['message'] = "Validation error"
            data['errors'] = response.data
    else:
        data['message'] = str(response.data)
        data['errors'] = {}

    response.data = data
    return response
