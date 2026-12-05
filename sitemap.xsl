<?xml version="1.0" encoding="UTF-8"?>
<xsl:stylesheet version="1.0"
  xmlns:xsl="http://www.w3.org/1999/XSL/Transform"
  xmlns:sm="http://www.sitemaps.org/schemas/sitemap/0.9"
  exclude-result-prefixes="sm">
<xsl:output method="html" encoding="UTF-8" indent="yes"/>
<xsl:template match="/">
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1"/>
<title>Sitemap</title>
<style>
  body{margin:0;background:#FAF8F3;color:#0E1726;font:16px/1.55 system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif}
  main{max-width:880px;margin:0 auto;padding:40px 20px 72px}
  h1{font-size:28px;margin:0 0 8px}
  .note{color:#5E6676;margin:0 0 24px}
  a{color:#2F6FB0}
  ol{padding-left:22px} li{margin:3px 0;overflow-wrap:anywhere}
</style>
</head>
<body>
<main>
<h1>Sitemap</h1>
<p class="note">This is the machine-readable sitemap used by search engines. A designed version of the same pages is at <a href="sitemap.html">sitemap.html</a>.</p>
<p><xsl:value-of select="count(sm:urlset/sm:url)"/> URLs</p>
<ol>
  <xsl:for-each select="sm:urlset/sm:url">
    <li><a href="{sm:loc}"><xsl:value-of select="sm:loc"/></a>
      <xsl:if test="sm:lastmod"> · updated <xsl:value-of select="sm:lastmod"/></xsl:if>
    </li>
  </xsl:for-each>
</ol>
</main>
</body>
</html>
</xsl:template>
</xsl:stylesheet>
