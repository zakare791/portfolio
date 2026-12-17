# frozen_string_literal: true

# Liquid-Filter: gibt Text als HTML-Zeichencodes aus (z. B. "a" wird zu "&#x61;").
# Gedacht für E-Mail-Adressen: Browser zeigen sie normal an, im Quelltext steht kein Klartext.
# Läuft bei einem Build mit Plugins (lokal oder per GitHub-Actions-Workflow). Beim klassischen
# GitHub-Pages-Build ohne Plugins bleibt die Adresse unverändert sichtbar, die Seite funktioniert trotzdem.
module Jekyll
  module ObfuscateEmailFilter
    def obfuscate_email(input)
      input.to_s.each_char.map { |c| format("&#x%X;", c.ord) }.join
    end
  end
end

Liquid::Template.register_filter(Jekyll::ObfuscateEmailFilter)
