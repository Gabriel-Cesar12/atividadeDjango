
from django.http import HttpResponse

def home(request):
    return HttpResponse("Página inicial")

def sobre(request):
    return HttpResponse("Página sobre")

def projetos (request):
    return HttpResponse("Página de projetos")

def contatos(request):
    return HttpResponse("Página de contatos")


def home(request):
    html="""
    <h1> Sistema Institucional</h1>
    <p> esse é um sistemas institucional que apresenta diversas informações sobre os nossos projetos e dados. <br>
    fique a vontade para entrar em contato com os nossos canais de comunicação. </p>

    <a href="/sobre/" > Sobre a Instituição</a><br>
    <a href="/projetos/"> Projetos da Instituição</a><br>
    <a href="/contatos/"> Contatos, Fale Conosco!!!</a><br>
"""
    return HttpResponse(html)

def sobre(request):
    html="""
    <h1> Sobre </h1>

    <p> Este projeto foi criado para mostrar paginas internas no django.</p>
    <p>Equipe: Gabriel Cesar</p>

    <a href="/">Voltar</a>
"""
    return HttpResponse(html)

def projetos(request):
    html="""
     <h1> Projetos</h1>

    <table border="1">
        <tr>
            <th> Projetos </th>
            <th> Descrição </th> 
        </tr>
        <tr>
            <td> Sistemas de bibliotecas <br> Sistemas de carro </td>
            <td> controle de livros <br> controle de peças</td>
        </tr>

    <a href="/">Voltar</a>
"""
    return HttpResponse(html)

def contatos(request):
    html="""
    <h1> Contatos </h1>

    <p> Email: sistemainstitucional@gmail.com</p>
    <p> telefone: 81 99676-8445 </p>
    <p> Instituição Loud </p>
    <p> Dev: Gabriel Cesar </p>

    <a href="/"> Voltar </a>
"""
    return HttpResponse(html)