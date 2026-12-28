"""Generate the public agenda from reviewed, public-only data."""
from datetime import date
from html import escape
import json


def render(data):
    seen = set()
    cards = []
    for event in sorted(data['events'], key=lambda e: (e['date'], e['id'])):
        start = date.fromisoformat(event['date'])
        end = date.fromisoformat(event['endDate'])
        if event['id'] in seen or end < start or start.year != data['year'] or end.year != start.year:
            raise ValueError(f'Invalid agenda event: {event["id"]}')
        seen.add(event['id'])
        day = start.strftime('%d/%m')
        period = f'<time datetime="{start}">{day}</time>'
        if end != start:
            period += f' – <time datetime="{end}">{end.strftime("%d/%m")}</time>'
        deadline = '<span class="agenda-tag">Prazo acadêmico</span>' if event['deadline'] else ''
        hours = f' · {escape(event["time"])}' if event['time'] else ''
        cards.append(f'<li class="agenda-event" data-start="{start}" data-end="{end}" '
                     f'data-semester="{escape(event["semester"], quote=True)}" data-deadline="{str(event["deadline"]).lower()}">'
                     f'<div class="agenda-date">{period}</div><div><h2>{escape(event["title"])}</h2>'
                     f'<p>{escape(event["audience"])}{hours}</p>{deadline}</div></li>')
    return ('<ul class="agenda-list" id="agenda-list">\n' + '\n'.join(cards) + '\n</ul>')


def source(data):
    verified = date.fromisoformat(data['verified']).strftime('%d/%m/%Y')
    return (f'<p>Fonte: <a href="{escape(data["source"], quote=True)}" target="_blank" rel="noopener noreferrer">'
            f'Anexo I do calendário acadêmico UFTM · sede Uberaba</a>. '
            f'Datas importadas do portal GAIA, com fonte registrada em {verified}. '
            'Consulte a publicação oficial para alterações e instruções específicas.</p>')
