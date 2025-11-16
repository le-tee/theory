import qrcode
from PIL import Image, ImageDraw, ImageFont
import json

def create_interactive_html(fig_json_path, output_html_path):
    with open(fig_json_path, 'r') as f:
        fig_data = json.load(f)

    node_paragraphs = {
        'Critical Theory': 'Critical Theory interrogates power, ideology, and social structures, originating from the Frankfurt School. It critiques capitalist modernity and instrumental reason, aiming to uncover conditions of domination and possibilities for emancipation (Horkheimer & Adorno, 1944).',
        'Posthumanism': 'Posthumanism challenges human exceptionalism and critiques anthropocentrism, arguing for a decentered subjectivity entangled with technology and nonhuman actors (Braidotti, 2013).',
        'Critical Posthumanism': 'Critical Posthumanism critiques universalist humanism and species hierarchy, advocating ethical frameworks beyond anthropocentrism (Wolfe, 2010).',
        'Cultural Posthumanism': 'Cultural Posthumanism examines cultural texts and media, critiquing technocentric narratives while exploring hybridity and embodiment (Hayles, 1999).',
        'Philosophical Posthumanism': 'Philosophical Posthumanism critiques Cartesian dualism and argues for relational ontology and distributed agency (Ferrando, 2019).',
        'Queer Posthumanism': 'Queer Posthumanism integrates queer theory with posthumanist critiques, challenging heteronormativity and exploring fluid identities (Chen, 2012).',
        'Black Posthumanism': 'Black Posthumanism critiques racialized humanism and colonial legacies, arguing for rethinking humanity through Black studies (Jackson, 2020).',
        'Afrofuturism': 'Afrofuturism critiques colonial futurity and imagines liberatory Black futures through speculative aesthetics (Womack, 2013).',
        'Indigenous Posthumanism': 'Indigenous Posthumanism critiques Western ontologies and emphasizes relationality, kinship, and land-based epistemologies (Todd, 2016).',
        'Disability Studies Posthumanism': 'Disability Studies Posthumanism critiques ableist norms and advocates for interdependence and technological embodiment (Kafer, 2013).',
        'New Materialism': 'New Materialism critiques the linguistic turn and argues for matter’s agency and entanglement with discourse (Coole & Frost, 2010).',
        'Feminist New Materialism': 'Feminist New Materialism critiques patriarchal epistemologies and foregrounds embodied, situated knowledge (Barad, 2007).',
        'Queer New Materialism': 'Queer New Materialism critiques normativity and explores material performativity and fluidity (Hird, 2012).',
        'Speculative Realism': 'Speculative Realism critiques correlationism and argues for reality beyond human access (Meillassoux, 2008).',
        'Object-Oriented Ontology': 'Object-Oriented Ontology critiques anthropocentrism and argues for the autonomy of objects and flat ontology (Harman, 2011).',
        'Indigenous New Materialism': 'Indigenous New Materialism critiques extractivism and centers animacy and reciprocal relations with matter (Watts, 2013).',
        'Techno-Ecology': 'Techno-Ecology critiques technocapitalism and advocates ecological ethics in technological systems (Parikka, 2015).',
        'Haraway’s Cyborg Theory': 'Haraway’s Cyborg Theory critiques essentialism and argues for hybrid identities disrupting binaries (Haraway, 1985).',
        'Barad’s Agential Realism': 'Barad’s Agential Realism critiques representationalism and argues for intra-action and material-discursive entanglement (Barad, 2007).',
        'Actor-Network Theory': 'Actor-Network Theory critiques hierarchical causality and argues for distributed agency in networks (Latour, 2005).',
        'Transhumanism': 'Transhumanism critiques biological limits and advocates technological enhancement of human capacities (Bostrom, 2005).'
    }

    html_content = f"<!DOCTYPE html><html><head><meta charset='utf-8'><title>Interactive Critical Theory Map</title><script src='https://cdn.plot.ly/plotly-latest.min.js'></script><style>body {{ font-family: Arial, sans-serif; margin: 0; display: flex; }}#graph {{ width: 70%; height: 100vh; }}#sidebar {{ width: 30%; padding: 20px; border-left: 1px solid #ccc; overflow-y: auto; }}h2 {{ margin-top: 0; }}</style></head><body><div id='graph'></div><div id='sidebar'>Click a node to see details.</div><script>var fig = {json.dumps(fig_data)};Plotly.newPlot('graph', fig.data, fig.layout);var sidebar = document.getElementById('sidebar');var nodeInfo = {json.dumps(node_paragraphs)};document.getElementById('graph').on('plotly_click', function(data) {{var nodeName = data.points[0].text;var description = nodeInfo[nodeName] || 'No description available.';sidebar.innerHTML = '<h2>' + nodeName + '</h2><p>' + description + '</p>';}});</script></body></html>"

    with open(output_html_path, 'w', encoding='utf-8') as f:
        f.write(html_content)

def create_poster(network_img_path, output_png, output_pdf):
    qr_links = {
        'Posthumanism': 'https://en.wikipedia.org/wiki/Posthumanism',
        'New Materialism': 'https://en.wikipedia.org/wiki/New_materialism',
        'Feminist Theory': 'https://en.wikipedia.org/wiki/Feminist_theory',
        'Indigenous Perspectives': 'https://www.taylorfrancis.com/books/mono/10.4324/9780429505013/indigenous-futures',
        'Disability Studies': 'https://en.wikipedia.org/wiki/Disability_studies',
        'Techno-Ecology': 'https://www.sciencedirect.com/topics/earth-and-planetary-sciences/technoecology'
    }

    network_img = Image.open(network_img_path)
    poster_width = network_img.width + 600
    poster_height = network_img.height + 200
    poster = Image.new('RGB', (poster_width, poster_height), 'white')
    poster.paste(network_img, (50, 50))

    font = ImageFont.load_default()
    draw = ImageDraw.Draw(poster)
    draw.text((50, 20), 'Expanded Critical Theory Map with QR Codes', font=font, fill='black')

    x_offset = network_img.width + 100
    y_offset = 100
    for category, link in qr_links.items():
        qr = qrcode.QRCode(version=1, box_size=6, border=2)
        qr.add_data(link)
        qr.make(fit=True)
        img_qr = qr.make_image(fill_color='black', back_color='white')
        poster.paste(img_qr, (x_offset, y_offset))
        draw.text((x_offset, y_offset + img_qr.height + 5), category, font=font, fill='black')
        y_offset += img_qr.height + 40

    poster.save(output_png)
    poster.convert('RGB').save(output_pdf)

# Example usage:
# create_interactive_html('revised_expanded_network.json', 'interactive_critical_theory_map.html')
# create_poster('revised_expanded_network.png', 'critical_theory_poster.png', 'critical_theory_poster.pdf')
