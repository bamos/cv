{% extends "section.md" %}

{% block body %}
{{ total_stars }} GitHub stars across all repositories.

<hr>

<ol>
{% for item in items %}
<li>
    <span class='cvdate'>{{ item.year }}</span>
    <a href="{{ item.repo_url }}">{{ item.name }}</a>
    <span style="white-space: nowrap">
    | <i class="fa fas fa-star"></i>&nbsp;{{ item.stars }}
    </span>
    {% if item.desc %} <span style='color: gray;'>| <em>{{ item.desc }}</em></span>{% endif %}
</li>
{% endfor %}
</ol>
{% endblock body %}
