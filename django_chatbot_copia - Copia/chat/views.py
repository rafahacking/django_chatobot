from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage

def home(request):
    return JsonResponse({
        'message': 'API Django + React Chatbot',
        'status': 'online',
        'endpoints': {
            'chat': '/api/chat/ (POST)'
        },
        'frontend': 'http://localhost:3000'
    })

@csrf_exempt
@api_view(['POST'])
def chat_api(request):
    try:
        mensagem_usuario = request.data.get('mensagem')
        
        if not mensagem_usuario:
            return Response(
                {'erro': 'Mensagem é obrigatória'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        mensagem_lower = mensagem_usuario.lower().strip()
        
        if mensagem_lower == "suporte":
            return Response({
                'resposta': 'Para acessar o suporte, navegue até a página de Suporte no menu. Caso queira uma pergunta específica, pode perguntar diretamente aqui!',
                'tipo': 'suporte'
            })
        
        if mensagem_lower in ["contato", "entrar em contato", "fale conosco"]:
            return Response({
                'resposta': 'Para entrar em contato, acesse a página de Contato no menu e preencha o formulário. Nossa equipe retornará em breve!',
                'tipo': 'contato'
            })
        
        chat = ChatGroq(
            temperature=0.7,
            model="llama-3.3-70b-versatile",
            groq_api_key=""
        )
        
        resposta = chat.invoke([HumanMessage(content=mensagem_usuario)]).content
        
        return Response({'resposta': resposta})
        
    except Exception as e:
        return Response(
            {'erro': f'Erro ao gerar resposta: {str(e)}'}, 
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )
