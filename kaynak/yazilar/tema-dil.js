const attrs=/^\/(\d{4}\/\d\d\/.+|p\/(articles|yazilar))\.html$/.test(location.pathname)?['yazi',/(-en|\/articles)\.html$/.test(location.pathname)?'en':'tr']:classify(location.pathname),
