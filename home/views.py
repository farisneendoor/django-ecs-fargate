
from django.http import HttpResponse

def home(request):
    return HttpResponse("""
        <html>
            <body>
                <h1>Welcome to Django ECS Project</h1>
                <h2>Application Running Successfully!!</h2>
                <p>Powered by Python and Django.</p>
            </body>
        </html>
    """)
