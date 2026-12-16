# A conferência das texturas do site (o pedido nº 724 do plugin Clique e
# Corte): cada imagem da lista.json existe, tem a soma e o tamanho da lista,
# e — a que não é cor lisa — não é espelhada, não tem emenda numa medida
# menor que 2 m (a borda de um lado não casa com a do outro) e tem pelo
# menos 0,25 ponto por mm (4 mm por ponto).
#   python ferramentas/conferir.py        (a saída 1: alguma falhou)
import hashlib, json, os, sys
import numpy as np
from PIL import Image

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MIN_PX_MM = 0.25
ESPELHO = 0.97
EMENDA = 4.0
LISA = 2.0
# As que ainda esperam a imagem do fabricante (o desenho não casa na emenda):
# aviso, não falha
ESPERANDO = {'texturas/duratex_chevron.jpg', 'texturas/duratex_delicate.jpg'}

def conferir(t):
    erros = []
    p = os.path.join(RAIZ, t['arquivo'])
    if not os.path.isfile(p):
        return ['o arquivo não existe']
    b = open(p, 'rb').read()
    if len(b) != t.get('bytes') or hashlib.sha256(b).hexdigest() != t.get('sha256'):
        erros.append('a soma ou o tamanho diferente da lista')
    a = np.asarray(Image.open(p).convert('L'), dtype=float)
    h, w = a.shape
    if a.std() < LISA:
        return erros
    if min(w / t['largura'], h / t['altura']) < MIN_PX_MM:
        erros.append('pequena demais: %.2f ponto/mm' % min(w / t['largura'], h / t['altura']))
    for eixo, medida in ((1, t['largura']), (0, t['altura'])):
        m = a if eixo == 0 else a.T
        n = m.shape[0] // 2
        um, outro, igual = m[:n], m[m.shape[0] - n:][::-1], m[m.shape[0] - n:]
        # o espelho: a metade virada igual à outra — e bem mais que sem virar
        # (as listras retas, o canaletado, são iguais dos dois jeitos). O
        # espelho na metade de 2.750 mm ou mais (o do fabricante, na emenda
        # de duas chapas) nunca cai dentro de uma peça
        if medida / 2 < 2750 and um.std() > 0 and outro.std() > 0:
            virada = np.corrcoef(um.ravel(), outro.ravel())[0, 1]
            reta = np.corrcoef(um.ravel(), igual.ravel())[0, 1]
            if virada > ESPELHO and virada - reta > 0.1:
                erros.append('espelhada (%s)' % ('na largura' if eixo == 1 else 'na altura'))
        if medida < 2000:
            borda = np.abs(m[0] - m[-1]).mean()
            meio = np.abs(m[n] - m[n + 1]).mean() + 1
            if borda / meio > EMENDA:
                erros.append('emenda %s (%.1f)' % ('na largura' if eixo == 1 else 'na altura', borda / meio))
    return erros

def main():
    d = json.load(open(os.path.join(RAIZ, 'lista.json'), encoding='utf8'))
    falhas = avisos = 0
    for t in d['texturas']:
        e = conferir(t)
        if not e:
            continue
        if t['arquivo'] in ESPERANDO:
            avisos += 1
            print('AVISO', t['arquivo'], '; '.join(e))
        else:
            falhas += 1
            print('FALHA', t['arquivo'], '; '.join(e))
    print('%d imagens, %d falha(s), %d aviso(s)' % (len(d['texturas']), falhas, avisos))
    return 1 if falhas else 0

if __name__ == '__main__':
    sys.exit(main())
