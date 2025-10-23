from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage

def home(request):
    return render(request, 'chat/home.html')

@csrf_exempt
def chat_api(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            mensagem_usuario = data.get('mensagem')
            
            if not mensagem_usuario:
                return JsonResponse({'erro': 'Mensagem é obrigatória'}, status=400)
            
            mensagem_lower = mensagem_usuario.lower().strip()
            
            if mensagem_lower == "suporte":
                resposta = '<a href="#" onclick="showPage(\'support\'); toggleChat(); return false;" style="color: #667eea; text-decoration: underline; font-weight: bold;">Clique aqui para acessar a página de Suporte</a><br><br>Caso queira uma pergunta específica, pode perguntar diretamente aqui no chat!'
                return JsonResponse({'resposta': resposta, 'html': True}, status=200)
            
            if mensagem_lower in ["contato", "entrar em contato", "fale conosco"]:
                resposta = '<a href="#" onclick="showPage(\'contact\'); toggleChat(); return false;" style="color: #667eea; text-decoration: underline; font-weight: bold;">Clique aqui para acessar a página de Contato</a><br><br>Preencha o formulário e nossa equipe retornará em breve!'
                return JsonResponse({'resposta': resposta, 'html': True}, status=200)
            
            chat = ChatGroq(
                temperature=0.7,
                model="llama-3.3-70b-versatile",
                groq_api_key="..."
            )
            
            resposta = chat.invoke([HumanMessage(content=mensagem_usuario)]).content
            
            return JsonResponse({'resposta': resposta}, status=200)
            
        except Exception as e:
            return JsonResponse({'erro': f'Erro ao gerar resposta: {str(e)}'}, status=500)
    
    return JsonResponse({'erro': 'Método não permitido'}, status=405)
