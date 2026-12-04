import data from './campaign-examples.json' with {type:'json'};
const esc = s => String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
export function renderCampaignExample(path) {
  if (path === 'gestion-redes-sociales-fontaneros') return '';
  const sample=data[path];
  if (!sample) throw new Error(`Ejemplo publicitario pendiente: ${path}`);
  return `<section class="d360-campaign" id="ejemplo-campana" aria-labelledby="ejemplo-campana-title"><div><p class="d360-campaign__kicker">De la publicidad a la conversación</p><h2 id="ejemplo-campana-title">Una campaña pensada para ${esc(sample[0])}</h2><p>Ejemplo ilustrativo de una posible campaña. Se adaptaría a los servicios, la zona y el material autorizado del negocio.</p><ol><li><b>Qué promocionar:</b> ${esc(sample[1])}</li><li><b>A quién llegar:</b> se define la zona en la que el negocio puede atender y la audiencia pertinente, con las opciones y normas de la plataforma.</li><li><b>Qué ocurre después:</b> el anuncio invita a contactar. La vendedora con IA puede orientar la conversación en los canales disponibles y el equipo atiende la siguiente acción.</li><li><b>Qué medimos:</b> inversión, alcance y consultas registradas; las ventas se verifican con el negocio.</li></ol><p>Es una propuesta, no una campaña real ni una garantía de clientes o ventas. La activación de anuncios de Scale en España está pendiente de confirmar.</p></div></section>`;
}
