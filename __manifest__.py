{
    "name": "Theshop Hub Theme",
    "version": "19.0.1.0.0",
    "summary": "Dark community hub theme for Odoo 19 website",
    "category": "Website/Theme",
    "author": "Your Company",
    "depends": ["website"],
    "data": [
        "views/templates.xml",
        "views/pages.xml",
        "views/snippets.xml"
    ],
    "assets": {
        "website.assets_frontend": [
            "theme_theshop/static/src/scss/theme.scss",
            "theme_theshop/static/src/js/theme.js"
        ]
    },
    "license": "LGPL-3",
    "application": true,
    "installable": true
}
