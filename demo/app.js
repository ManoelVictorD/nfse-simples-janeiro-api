
const form = document.querySelector('#formulario');
const saida = document.querySelector('#resultado');
form.addEventListener('submit', (evento) => {
  evento.preventDefault();
  const regime = document.querySelector('#regime').value;
  const documento = document.querySelector('#documento').value;
  const data = document.querySelector('#data').value;
  const noRecorte = regime === 'simples' && documento === 'nfse';
  const informar = noRecorte ? data >= '2027-01-01' : null;
  const cobrar = data >= '2027-03-01';
  const situacao = !noRecorte ? 'conferir fora do recorte'
    : informar && !cobrar ? 'informar sem cobrar'
    : informar ? 'informar e cobrar' : 'antes da obrigação';
  saida.textContent = '';
  const titulo = document.createElement('h2');
  titulo.textContent = situacao;
  const detalhe = document.createElement('p');
  detalhe.textContent = `Informar IBS e CBS: ${informar === null ? 'conferir norma específica' : informar ? 'sim' : 'ainda não'}. Cobrança: ${cobrar ? 'vigente' : 'só a partir de 01/03/2027'}. Fonte: Ato Conjunto RFB/CGIBS nº 7/2026 e STF em 21/12/2026.`;
  saida.append(titulo, detalhe);
});
