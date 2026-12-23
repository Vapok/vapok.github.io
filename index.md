---
layout: default
title: Home
---

{% include ascii-banner.html %}

{% assign featured_mod = site.mods | where: "slug", "tradechatui" | first %}
{% if featured_mod == nil %}
  {% assign featured_mod = site.data.mods | where: "slug", "tradechatui" | first %}
{% endif %}

{% assign secondary_mod = site.mods | where: "slug", "community-dkp-forever" | first %}
{% if secondary_mod == nil %}
  {% assign secondary_mod = site.data.mods | where: "slug", "community-dkp-forever" | first %}
{% endif %}

<!-- FEATURED ADDON SPOTLIGHT -->
<section id="featured-mod" class="featured-spotlight-section" aria-label="Featured Addon Spotlight">
  <div class="section-header">
    <div class="section-title">
      <span>// SPOTLIGHT_RELEASE</span>
      <span class="section-title-tag">[ WOW: FOREVER ADDON ]</span>
    </div>
    <div class="featured-status-tag">
      <span class="telemetry-radar-dot" style="background: var(--glacial-mint); box-shadow: 0 0 8px var(--glacial-mint); width: 7px; height: 7px; border-radius: 50%; display: inline-block;" aria-hidden="true"></span>
      <span>STATUS: LIVE ON CURSEFORGE // {{ featured_mod.version | default: 'v1.0.2' }}</span>
    </div>
  </div>

  <div class="featured-spotlight-box">
    <div class="featured-spotlight-grid">
      
      <!-- LEFT: METADATA & VALUE PROPOSITION -->
      <div class="featured-spotlight-info">
        <div class="featured-badge-row">
          <span class="status-badge mint">★ NEW FEATURED</span>
          <span class="status-badge amber">WOW: FOREVER</span>
          <span class="status-badge purple">CURSEFORGE</span>
          <span class="status-badge cyan">TRADE &amp; ADVERTISER</span>
        </div>

        <div class="featured-header-row">
          <a href="{{ '/mods/tradechatui/' | relative_url }}" class="featured-icon-link" aria-label="View TradeChatUI Dossier">
            <img src="{{ featured_mod.icon | default: '/assets/images/mods/tradechatui/icon.png' | relative_url }}" alt="TradeChatUI Icon" class="featured-mod-icon">
          </a>
          <div>
            <h2 class="featured-mod-title">
              <a href="{{ '/mods/tradechatui/' | relative_url }}">TradeChatUI</a>
            </h2>
            <div class="featured-mod-subhead">
              Personal Trade Chat Feed, Threaded Whispers &amp; Ad Composer for World of Warcraft: Forever
            </div>
          </div>
        </div>

        <p class="featured-mod-desc">
          A calmer, smarter way to keep up with Trade chat in <strong>World of Warcraft: Forever</strong>. Sort live posts into <strong>Selling</strong>, <strong>Buying</strong>, and <strong>Services</strong> tabs with gold highlights matching your character's known recipes, class services, bag items, and Watchlist, manage private <strong>Whispers</strong> in per-player threads, and compose timed ads with live <code>%sl%</code> skill tokens.
        </p>

        <!-- Key Feature Highlights -->
        <div class="featured-highlights-grid">
          <div class="featured-highlight-item">
            <span class="highlight-bullet">📊</span>
            <div>
              <strong>Sorted Trade Feed (Selling / Buying / Services):</strong> Live WTS, WTB, and crafting/class service tabs with All/Relevant toggle, duplicate collapsing, and gold match tags.
            </div>
          </div>
          <div class="featured-highlight-item">
            <span class="highlight-bullet">📢</span>
            <div>
              <strong>Ad Composer &amp; Source Browser:</strong> Saved templates, profession/class/bag item chips, WTS/WTB/LFW/LF tag helpers, live <code>%sl%</code> skill tokens, and click-to-post repeat timers.
            </div>
          </div>
          <div class="featured-highlight-item">
            <span class="highlight-bullet">💬</span>
            <div>
              <strong>Quiet Trade Chat &amp; Threaded Whispers:</strong> Dedicated Trade Only stream with chatter filtering, one Whisper thread per player, and a city launcher with match &amp; unread badges.
            </div>
          </div>
          <div class="featured-highlight-item">
            <span class="highlight-bullet">🔥</span>
            <div>
              <strong>Free &amp; Open Source on CurseForge:</strong> Built natively for Forever client <code>1.60.1</code> (<code>16001</code>) using authentic WoW frames with zero external dependencies.
            </div>
          </div>
        </div>

        <!-- Specs row -->
        <div class="featured-specs-row">
          <div class="featured-spec-chip">
            <span class="spec-label">GAME:</span>
            <span class="spec-val">WOW: FOREVER</span>
          </div>
          <div class="featured-spec-chip">
            <span class="spec-label">VERSION:</span>
            <span class="spec-val">{{ featured_mod.version | default: 'v1.0.2' }}</span>
          </div>
          <div class="featured-spec-chip">
            <span class="spec-label">PLATFORM:</span>
            <span class="spec-val">CURSEFORGE</span>
          </div>
          <div class="featured-spec-chip">
            <span class="spec-label">CLIENT:</span>
            <span class="spec-val">1.60.1 (16001)</span>
          </div>
        </div>

        <!-- Action buttons -->
        <div class="featured-actions-row">
          <a href="{{ '/mods/tradechatui/' | relative_url }}" class="cyber-btn btn-mint" style="font-size: 0.85rem; padding: 0.55rem 1.15rem;">
            [ 📂 VIEW DOSSIER &amp; GALLERY &rarr; ]
          </a>
          <a href="{{ featured_mod.curseforge_url | default: 'https://www.curseforge.com/wow/addons/tradechatui' }}" target="_blank" rel="noopener noreferrer" class="cyber-btn btn-amber" style="font-size: 0.82rem; padding: 0.55rem 0.95rem;">
            [ 🔥 DOWNLOAD ON CURSEFORGE ]
          </a>
          <a href="{{ featured_mod.website_url | default: 'https://github.com/Vapok/TradeChatUI' }}" target="_blank" rel="noopener noreferrer" class="cyber-btn" style="font-size: 0.82rem; padding: 0.55rem 0.95rem;">
            [ &lt;/&gt; GITHUB SOURCE ]
          </a>
          <a href="https://www.curseforge.com/members/vapok/projects" target="_blank" rel="noopener noreferrer" class="cyber-btn btn-secondary" style="font-size: 0.82rem; padding: 0.55rem 0.85rem;">
            [ ALL CURSEFORGE ADDONS ]
          </a>
        </div>
      </div>

      <!-- RIGHT: INTERACTIVE SCREENSHOT SHOWCASE -->
      <div class="featured-spotlight-media">
        {% assign first_gallery = featured_mod.gallery.first %}
        <div class="featured-preview-frame">
          <div class="featured-preview-header">
            <div class="preview-header-title">
              <span class="preview-dot"></span>
              <span id="featured-frame-file">// FEED: {{ first_gallery.image | split: '/' | last }}</span>
            </div>
            <div style="display: flex; align-items: center; gap: 0.6rem;">
              <button type="button" id="featured-expand-btn" class="preview-expand-btn cyber-btn" title="Open full resolution in lightbox">[ ⛶ FULLSCREEN ]</button>
              <a href="{{ '/mods/tradechatui/#gallery' | relative_url }}" class="preview-gallery-link">
                [ FULL GALLERY &rarr; ]
              </a>
            </div>
          </div>

          <div id="featured-preview-stage" class="featured-preview-stage" role="button" tabindex="0" title="Click to view full resolution screenshot" aria-label="View full resolution screenshot in lightbox">
            <img id="featured-preview-img" 
                 src="{{ first_gallery.image | relative_url }}" 
                 alt="{{ first_gallery.title | escape }}" 
                 class="featured-preview-img">
            <div class="featured-stage-badge">[ ⛶ CLICK FOR FULL RESOLUTION ]</div>
          </div>

          <div class="featured-preview-caption">
            <div id="featured-caption-title" class="featured-caption-title">{{ first_gallery.title }}</div>
            <div id="featured-caption-desc" class="featured-caption-desc">{{ first_gallery.desc }}</div>
          </div>

          <!-- Thumbnail Strip (All 6 Screenshots) -->
          <div class="featured-thumb-strip cols-3" role="tablist" aria-label="Featured Screenshots">
            {% for item in featured_mod.gallery %}
              <button type="button" class="featured-thumb-btn{% if forloop.first %} active{% endif %}" 
                      data-index="{{ forloop.index0 }}"
                      data-img="{{ item.image | relative_url }}"
                      data-file="{{ item.image | split: '/' | last }}"
                      data-title="{{ item.title | escape }}"
                      data-desc="{{ item.desc | escape }}"
                      aria-label="View {{ item.title | escape }}">
                <img src="{{ item.thumb | default: item.image | relative_url }}" alt="{{ item.title | escape }}">
                <span>{{ item.title | truncate: 16 }}</span>
              </button>
            {% endfor %}
          </div>
        </div>
      </div>

    </div>
  </div>
</section>

<!-- SECONDARY FEATURED ADDON -->
<section id="secondary-featured-mod" class="secondary-spotlight-section" aria-label="Also Featured Addon">
  <div class="section-header">
    <div class="section-title">
      <span>// ALSO_FEATURED</span>
      <span class="section-title-tag">[ WOW: FOREVER &bull; RAID &amp; LOOT ]</span>
    </div>
    <div class="featured-status-tag secondary-status-tag">
      <span>{{ secondary_mod.version | default: 'v2.0.0' }}{% if secondary_mod.downloads and secondary_mod.downloads != '' %} // {{ secondary_mod.downloads }} CURSEFORGE DOWNLOADS{% endif %}</span>
    </div>
  </div>

  <div class="secondary-spotlight-box">
    <div class="secondary-spotlight-grid">

      <!-- LEFT: COMPACT METADATA -->
      <div class="secondary-spotlight-info">
        <div class="featured-badge-row secondary-badge-row">
          <span class="status-badge cyan">★ ALSO FEATURED</span>
          <span class="status-badge amber">WOW: FOREVER</span>
          <span class="status-badge mint">DKP &amp; NON-DKP LOOT</span>
        </div>

        <div class="secondary-header-row">
          <a href="{{ '/mods/community-dkp-forever/' | relative_url }}" class="featured-icon-link" aria-label="View CommunityDKP Forever Dossier">
            <img src="{{ secondary_mod.icon | default: '/assets/images/mods/community-dkp-forever/icon.png' | relative_url }}" alt="CommunityDKP Forever Icon" class="secondary-mod-icon">
          </a>
          <div>
            <h3 class="secondary-mod-title">
              <a href="{{ '/mods/community-dkp-forever/' | relative_url }}">CommunityDKP Forever</a>
            </h3>
            <div class="secondary-mod-subhead">
              Premier Raiding PuG &amp; Guild DKP / Loot Council / MS &gt; OS +1 System
            </div>
          </div>
        </div>

        <p class="secondary-mod-desc">
          Carrying forward the 200K+ Classic CommunityDKP heritage, rebuilt for <strong>World of Warcraft: Forever</strong>. Run <strong>Guild Mode</strong> raids alongside cross-guild <strong>Community Teams</strong> with 4 DKP modes (including Zero Sum Roll) plus v2.0.0 Non-DKP modes: <strong>MS &gt; OS +1</strong> and <strong>Loot Council</strong>.
        </p>

        <div class="secondary-highlights-row">
          <span class="secondary-highlight-chip">🛡️ Guild &amp; Community Teams</span>
          <span class="secondary-highlight-chip">🎲 4 DKP Modes + Zero Sum Roll</span>
          <span class="secondary-highlight-chip">⚖️ MS &gt; OS +1 &amp; Loot Council</span>
          <span class="secondary-highlight-chip">⏱️ Raid Timer &amp; Audit Logs</span>
        </div>

        <div class="secondary-actions-row">
          <a href="{{ '/mods/community-dkp-forever/' | relative_url }}" class="cyber-btn btn-mint" style="font-size: 0.78rem; padding: 0.42rem 0.9rem;">
            [ 📂 VIEW DOSSIER &rarr; ]
          </a>
          <a href="{{ secondary_mod.curseforge_url | default: 'https://www.curseforge.com/wow/addons/community-dkp-forever-premier-raiding-guild-dkp' }}" target="_blank" rel="noopener noreferrer" class="cyber-btn btn-amber" style="font-size: 0.78rem; padding: 0.42rem 0.85rem;">
            [ 🔥 CURSEFORGE ]
          </a>
          <a href="{{ secondary_mod.wiki_url | default: 'https://github.com/Vapok/CommunityDKPForever/wiki/Home' }}" target="_blank" rel="noopener noreferrer" class="cyber-btn btn-secondary" style="font-size: 0.78rem; padding: 0.42rem 0.85rem;">
            [ 📖 WIKI &amp; GUIDES ]
          </a>
        </div>
      </div>

      <!-- RIGHT: COMPACT GALLERY PREVIEW -->
      <div class="secondary-spotlight-media">
        {% assign sec_first_gallery = secondary_mod.gallery.first %}
        <div id="secondary-preview-stage" class="secondary-preview-stage" role="button" tabindex="0" title="Open CommunityDKP Forever screenshot gallery" aria-label="Open CommunityDKP Forever screenshot gallery in lightbox">
          <img src="{{ sec_first_gallery.image | default: '/assets/images/mods/community-dkp-forever/gallery/01-roster-window.png' | relative_url }}"
               alt="{{ sec_first_gallery.title | default: 'CommunityDKP Forever Main DKP Roster Window' | escape }}"
               class="secondary-preview-img"
               loading="lazy">
          <div class="secondary-preview-overlay">
            <span class="secondary-preview-label">// ROSTER PREVIEW</span>
            <span class="secondary-preview-badge">[ ⛶ OPEN GALLERY ({{ secondary_mod.gallery.size | default: 8 }}) ]</span>
          </div>
        </div>
        <script type="application/json" id="secondary-featured-gallery-data">[{% for item in secondary_mod.gallery %}{"src":{{ item.image | relative_url | jsonify }},"title":{{ item.title | jsonify }},"desc":{{ item.desc | jsonify }}}{% unless forloop.last %},{% endunless %}{% endfor %}]</script>
      </div>

    </div>
  </div>
</section>

<!-- BACKER / FUEL CALLOUT -->
<section id="fuel" style="margin-top: 3.5rem;">
  <div style="background: linear-gradient(135deg, rgba(26, 20, 10, 0.85) 0%, rgba(6, 8, 14, 0.95) 100%); border: 1px solid rgba(251, 191, 36, 0.35); padding: 1.75rem; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 1.5rem; box-shadow: 0 0 20px rgba(251, 191, 36, 0.08);">
    <div style="max-width: 650px;">
      <div style="font-size: 0.75rem; color: var(--warning-amber); letter-spacing: 1px; margin-bottom: 0.35rem;">
        // DIRECTIVE // FUEL_THE_CREATOR: $$$
      </div>
      <h3 style="color: var(--warning-amber); font-size: 1.25rem; font-weight: 800; margin-bottom: 0.4rem;">
        Power the Next Mod &amp; Addon Release
      </h3>
      <p style="color: var(--text-main); font-size: 0.9rem; line-height: 1.55;">
        All mods and addons are 100% free and open-source. If my projects have saved you hours or elevated your gameplay, consider throwing some fuel into the reactor via Discord Subscriptions, Buy Me A Coffee, or PayPal.
      </p>
    </div>
    <div>
      <a href="{{ '/support/' | relative_url }}" class="cyber-btn btn-amber-solid scramble-hover" data-text="[ ⚡ FUEL THE DEV ]" style="font-size: 0.82rem; padding: 0.5rem 0.95rem; white-space: nowrap;">
        [ ⚡ FUEL THE DEV ]
      </a>
    </div>
  </div>
</section>

<!-- SERVER INFRASTRUCTURE SPONSOR -->
<!--googleoff: all-->
<section id="partner-infrastructure" data-nosnippet style="margin-top: 3.5rem;">
  <div class="section-header">
    <div class="section-title">
      <span>// INFRASTRUCTURE_PARTNER</span>
      <span class="section-title-tag">[ VALHEIM DEDICATED HOST ]</span>
    </div>
  </div>

  <div style="background: rgba(6, 8, 14, 0.85); border: 1px solid var(--border-subtle); padding: 1.25rem; backdrop-filter: blur(8px);">
    <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.75rem; flex-wrap: wrap; gap: 0.5rem;">
      <div style="display: flex; align-items: center; gap: 0.6rem;">
        <span class="status-badge mint">OFFICIAL HOST</span>
        <span style="font-size: 0.78rem; color: var(--ice-blue); letter-spacing: 0.5px;">SURVIVAL SERVERS // VALHEIM DEDICATED INSTANCE</span>
      </div>
      <span style="font-size: 0.78rem; color: var(--warning-amber); font-weight: 700; letter-spacing: 0.5px;">PROMO: [ 25% OFF CODE: VALHEIM25 ]</span>
    </div>

    <a href="https://www.survivalservers.com/services/game_servers/valheim/?ref=vapok" target="_blank" rel="nofollow sponsored noopener noreferrer" class="partner-banner-link" style="display: block; border: 1px solid rgba(100, 240, 252, 0.2); overflow: hidden; line-height: 0; box-shadow: 0 4px 20px rgba(0, 0, 0, 0.4);">
      <img src="{{ '/assets/images/sponsors/survivalservers-valheim-banner.png' | relative_url }}" alt="Survival Servers - Valheim 1.0 Dedicated Servers (25% off with code VALHEIM25)" style="width: 100%; height: auto; display: block; object-fit: contain;">
    </a>

    <div style="margin-top: 0.85rem; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 0.75rem; font-size: 0.84rem;">
      <span style="color: var(--text-muted); line-height: 1.45;">
        ⚡ <em>Survival Servers is the official dedicated server provider powering the upcoming <strong>Vapok Gaming Community</strong> Valheim world. Use promo code <code>VALHEIM25</code> for 25% off your own server.</em>
      </span>
      <a href="https://www.survivalservers.com/services/game_servers/valheim/?ref=vapok" target="_blank" rel="nofollow sponsored noopener noreferrer" class="cyber-btn" style="font-size: 0.78rem; padding: 0.4rem 0.85rem; white-space: nowrap;">
        [ VISIT SURVIVAL SERVERS &rarr; ]
      </a>
    </div>
  </div>
</section>
<!--googleon: all-->

<!-- ABOUT & PROTOCOLS -->
<section id="about" style="margin-top: 3.5rem;">
  <div class="section-header">
    <div class="section-title">
      <span>// CREATOR_DIRECTIVE</span>
      <span class="section-title-tag">[ ABOUT VAPOK GAMING ]</span>
    </div>
  </div>

  <div class="content-terminal-box" style="margin-top: 0;">
    <div class="markdown-body">
      <p>
        <strong>Vapok Gaming</strong> is a creator hub, community, and modding laboratory led by Vapok. We design and engineer robust, multiplayer-safe addons and modifications for <strong>World of Warcraft: Forever</strong>, <strong>Valheim</strong>, and <strong>Techtonica</strong>, and host collaborative game sessions across the PC gaming sphere.
      </p>
      
      <p>
        From guild DKP, raid loot, and Trade chat UI systems to survival automation and QoL utilities, every project prioritizes performance, customizability, clean architecture, and long-term data stability.
      </p>

      <hr>

      <div style="display: flex; gap: 1rem; flex-wrap: wrap;">
        <a href="{{ '/about/' | relative_url }}" class="cyber-btn btn-mint">
          [ &gt; FULL CREATOR DOSSIER ]
        </a>
        <a href="https://www.curseforge.com/members/vapok/projects" target="_blank" rel="noopener noreferrer" class="cyber-btn">
          [ 🔥 CURSEFORGE ADDONS ]
        </a>
        <a href="{{ '/servers/' | relative_url }}" class="cyber-btn">
          [ 🌐 COMMUNITY SERVERS ]
        </a>
        <a href="https://github.com/Vapok" target="_blank" rel="noopener noreferrer" class="cyber-btn">
          [ GITHUB REPOSITORIES ]
        </a>
        <a href="{{ '/support/' | relative_url }}" class="cyber-btn btn-amber">
          [ ⚡ DONATE &amp; SUPPORT ]
        </a>
        <a href="{{ '/terms-of-service' | relative_url }}" class="cyber-btn btn-secondary">
          [ LEGAL &amp; LICENSING ]
        </a>
      </div>
    </div>
  </div>
</section>
