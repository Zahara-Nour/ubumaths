// Display limits above/below for common operators
#show math.sum: math.limits
#show math.product: math.limits
#show math.integral: math.limits.with(inline: false)

// Redefine operators with limits: true
#let lim = math.op("lim", limits: true)
#let limsup = math.op("lim sup", limits: true)
#let liminf = math.op("lim inf", limits: true)
#let max = math.op("max", limits: true)
#let min = math.op("min", limits: true)
#let sup = math.op("sup", limits: true)
#let inf = math.op("inf", limits: true)

// Mise en page proche du PDF de l'élève : A4 sur deux colonnes
#set page(
  paper: "a4",
  margin: (x: 1cm, y: 1.5cm),
  columns: 2,
  // Filet vertical entre les deux colonnes (hauteur = zone de texte)
  background: place(center + horizon, line(
    angle: 90deg,
    length: 100% - 3cm,
    stroke: 0.3pt + luma(75%)
  )),
  // Badge du niveau puis titre de la fiche à gauche (notions et catégorie, ou
  // titre libre, ADR 0041), pour retrouver la fiche d'une feuille imprimée ;
  // numéro de page au centre ; gidouille + « chiph.re » à droite à partir de la
  // page 2 (la page 1 a le QR de l'en-tête)
  footer: context [
    #set text(size: 9pt, fill: gray)
    #grid(
      columns: (1fr, auto, 1fr),
      column-gutter: 1em,
      // Centré en hauteur : le badge ne décale ni le titre ni « n / N »
      align: (left + horizon, center + horizon, right + horizon),
      [Suites géométriques · Grands classiques],
      counter(page).display("1 / 1", both: true),
      if counter(page).get().first() > 1 [#box(height: 0.9em, baseline: 0.1em, image(bytes("<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 10 10\"><title>Gidouille</title><path d=\"M5 5L5.018 4.999L5.036 4.995L5.054 4.989L5.071 4.98L5.086 4.969L5.101 4.956L5.114 4.941L5.125 4.924L5.135 4.905L5.142 4.885L5.148 4.863L5.151 4.84L5.151 4.816L5.149 4.791L5.144 4.766L5.136 4.74L5.125 4.715L5.112 4.69L5.095 4.665L5.076 4.641L5.054 4.619L5.03 4.598L5.002 4.578L4.972 4.561L4.94 4.546L4.906 4.533L4.869 4.523L4.831 4.515L4.791 4.511L4.75 4.51L4.708 4.512L4.665 4.518L4.622 4.528L4.578 4.541L4.535 4.558L4.491 4.579L4.449 4.604L4.408 4.633L4.368 4.665L4.33 4.702L4.294 4.742L4.261 4.785L4.23 4.832L4.202 4.882L4.178 4.935L4.157 4.991L4.14 5.05L4.127 5.11L4.118 5.173L4.115 5.237L4.115 5.303L4.121 5.369L4.132 5.437L4.148 5.504L4.169 5.571L4.195 5.638L4.227 5.703L4.264 5.767L4.306 5.83L4.353 5.89L4.406 5.947L4.463 6.002L4.525 6.053L4.591 6.1L4.662 6.143L4.736 6.181L4.814 6.214L4.896 6.242L4.98 6.265L5.067 6.282L5.156 6.292L5.247 6.297L5.34 6.295L5.433 6.286L5.526 6.27L5.62 6.248L5.712 6.219L5.804 6.183L5.894 6.14L5.981 6.09L6.066 6.033L6.148 5.97L6.226 5.901L6.3 5.825L6.369 5.744L6.434 5.656L6.492 5.564L6.544 5.466L6.59 5.364L6.63 5.258L6.662 5.148L6.686 5.035L6.703 4.92L6.712 4.802L6.713 4.683L6.705 4.562L6.688 4.442L6.663 4.321L6.63 4.202L6.588 4.083L6.537 3.967L6.478 3.854L6.41 3.744L6.334 3.638L6.25 3.536L6.159 3.44L6.06 3.349L5.954 3.265L5.841 3.187L5.723 3.117L5.598 3.055L5.469 3.001L5.335 2.956L5.197 2.919L5.055 2.892L4.911 2.875L4.765 2.868L4.617 2.871L4.469 2.884L4.32 2.908L4.173 2.942L4.027 2.986L3.883 3.041L3.742 3.106L3.605 3.182L3.472 3.267L3.345 3.362L3.224 3.467L3.109 3.58L3.001 3.702L2.901 3.832L2.81 3.97L2.728 4.114L2.656 4.265L2.593 4.422L2.542 4.584L2.501 4.751L2.471 4.921L2.453 5.093L2.447 5.268L2.453 5.444L2.472 5.621L2.502 5.797L2.545 5.972L2.601 6.144L2.668 6.314L2.747 6.48L2.839 6.64L2.942 6.796L3.055 6.945L3.18 7.086L3.315 7.22L3.46 7.344L3.614 7.46L3.777 7.565L3.947 7.659L4.125 7.742L4.309 7.813L4.499 7.872L4.693 7.917L4.892 7.95L5.093 7.969L5.297 7.974L5.501 7.965L5.706 7.941L5.91 7.904L6.112 7.853L6.311 7.787L6.507 7.707L6.697 7.614L6.882 7.507L7.06 7.387L7.231 7.254L7.393 7.11L7.545 6.953L7.688 6.786L7.819 6.608L7.938 6.42L8.045 6.224L8.138 6.02L8.218 5.808L8.284 5.591L8.335 5.368L8.37 5.141L8.391 4.911L8.395 4.679L8.383 4.446L8.356 4.213L8.312 3.981L8.252 3.752L8.176 3.526L8.085 3.304L7.978 3.088L7.855 2.879L7.718 2.678L7.567 2.486L7.403 2.303L7.225 2.132L7.035 1.972L6.833 1.825L6.621 1.691L6.399 1.571L6.169 1.467L5.93 1.377L5.685 1.305L5.434 1.248L5.179 1.209L4.92 1.188L4.659 1.184L4.398 1.197L4.136 1.229L3.877 1.279L3.62 1.347L3.367 1.433L3.119 1.536L2.878 1.656L2.645 1.794L2.42 1.947L2.206 2.117L2.003 2.301L1.812 2.5L1.634 2.712L1.47 2.937L1.322 3.174L1.189 3.421L1.073 3.678L0.975 3.944L0.894 4.217L0.832 4.496L0.789 4.779L0.766 5.067L0.762 5.356L0.777 5.646L0.813 5.936L0.869 6.224L0.945 6.508L1.04 6.788L1.155 7.062L1.288 7.328L1.44 7.586\" fill=\"none\" stroke=\"#fc8f1b\" stroke-width=\"0.846\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/></svg>"), format: "svg", height: 100%))#h(0.3em)chiph.re]
    )
  ]
)

#set text(font: "New Computer Modern", size: 10pt, lang: "fr")
#set par(justify: true)
#set heading(numbering: none)

// Espacement des listes et respiration entre exercices
#set enum(spacing: 1.5em, tight: false)
#set list(spacing: 1.5em, tight: false)
#set block(spacing: 1.8em)

// En-tête sur toute la largeur, au-dessus des deux colonnes.
// Le fond blanc masque le filet vertical derrière le bandeau.
#place(top + center, scope: "parent", float: true)[
  #block(width: 100%, fill: white, inset: (bottom: 6pt), below: 1.2em)[
    #block(width: 100%, fill: rgb("#228b22"), inset: 10pt, below: 0.6em)[
      #align(center)[#text(size: 1.4em, weight: "bold", fill: white)[CORRECTION]]
    ]
    
    // Première ligne, trois colonnes de même largeur sur les côtés : badge du
    // niveau à gauche, titre au CENTRE DE LA PAGE, QR du site à droite
    // (« chiph.re » dessous). Dessous le titre, en petit gris : la catégorie d'un
    // titre composé ; rien sous un titre libre (ADR 0041). Titre = branche commune
    // des notions : les notions entre les deux.
    #grid(
      columns: (1fr, 3fr, 1fr),
      column-gutter: 0.5em,
      align: (left + horizon, center + horizon, right + horizon),
      [],
      [#text(size: 1.5em, weight: "bold")[Suites géométriques · Grands classiques]],
      [#box[#align(center)[#image(bytes("<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 37 37\"><title>QR code vers https://www.chiph.re</title><rect width=\"37\" height=\"37\" fill=\"#ffffff\"/><path d=\"M12.5 4H12.5a0.5 0.5 0 0 1 0.5 0.5V5H12V4.5a0.5 0.5 0 0 1 0.5 -0.5ZM14.5 4H15V5H14V4.5a0.5 0.5 0 0 1 0.5 -0.5ZM15 4H15.5a0.5 0.5 0 0 1 0.5 0.5V5H15V4ZM20.5 4H20.5a0.5 0.5 0 0 1 0.5 0.5V5H20V4.5a0.5 0.5 0 0 1 0.5 -0.5ZM22.5 4H22.5a0.5 0.5 0 0 1 0.5 0.5V4.5a0.5 0.5 0 0 1 -0.5 0.5H22.5a0.5 0.5 0 0 1 -0.5 -0.5V4.5a0.5 0.5 0 0 1 0.5 -0.5ZM24.5 4H24.5a0.5 0.5 0 0 1 0.5 0.5V4.5a0.5 0.5 0 0 1 -0.5 0.5H24.5a0.5 0.5 0 0 1 -0.5 -0.5V4.5a0.5 0.5 0 0 1 0.5 -0.5ZM12 5H13V6H12V5ZM14 5H15V6H14.5a0.5 0.5 0 0 1 -0.5 -0.5V5ZM15 5H16V6H15V5ZM16 5H16.5a0.5 0.5 0 0 1 0.5 0.5V6H16V5ZM20 5H21V6H20V5ZM21 5H21.5a0.5 0.5 0 0 1 0.5 0.5V5.5a0.5 0.5 0 0 1 -0.5 0.5H21V5ZM23.5 5H23.5a0.5 0.5 0 0 1 0.5 0.5V6H23V5.5a0.5 0.5 0 0 1 0.5 -0.5ZM12 6H13V7H12.5a0.5 0.5 0 0 1 -0.5 -0.5V6ZM13 6H13.5a0.5 0.5 0 0 1 0.5 0.5V7H13V6ZM15 6H16V7H15.5a0.5 0.5 0 0 1 -0.5 -0.5V6ZM16 6H17V7H16V6ZM17 6H17.5a0.5 0.5 0 0 1 0.5 0.5V7H17V6ZM19.5 6H20V7H19.5a0.5 0.5 0 0 1 -0.5 -0.5V6.5a0.5 0.5 0 0 1 0.5 -0.5ZM20 6H21V6.5a0.5 0.5 0 0 1 -0.5 0.5H20V6ZM23 6H24V7H23V6ZM24 6H24.5a0.5 0.5 0 0 1 0.5 0.5V7H24V6ZM13 7H14V7.5a0.5 0.5 0 0 1 -0.5 0.5H13.5a0.5 0.5 0 0 1 -0.5 -0.5V7ZM16 7H17V8H16.5a0.5 0.5 0 0 1 -0.5 -0.5V7ZM17 7H18V8H17V7ZM18 7H18.5a0.5 0.5 0 0 1 0.5 0.5V8H18V7ZM21.5 7H22V8H21.5a0.5 0.5 0 0 1 -0.5 -0.5V7.5a0.5 0.5 0 0 1 0.5 -0.5ZM22 7H23V8H22V7ZM23 7H24V8H23V7ZM24 7H25V8H24V7ZM15.5 8H15.5a0.5 0.5 0 0 1 0.5 0.5V8.5a0.5 0.5 0 0 1 -0.5 0.5H15.5a0.5 0.5 0 0 1 -0.5 -0.5V8.5a0.5 0.5 0 0 1 0.5 -0.5ZM17 8H18V9H17.5a0.5 0.5 0 0 1 -0.5 -0.5V8ZM18 8H19V9H18V8ZM20.5 8H20.5a0.5 0.5 0 0 1 0.5 0.5V9H20V8.5a0.5 0.5 0 0 1 0.5 -0.5ZM22 8H23V9H22V8ZM23 8H24V9H23V8ZM24 8H25V9H24V8ZM12.5 9H12.5a0.5 0.5 0 0 1 0.5 0.5V10H12V9.5a0.5 0.5 0 0 1 0.5 -0.5ZM14.5 9H14.5a0.5 0.5 0 0 1 0.5 0.5V10H14V9.5a0.5 0.5 0 0 1 0.5 -0.5ZM16.5 9H16.5a0.5 0.5 0 0 1 0.5 0.5V10H16V9.5a0.5 0.5 0 0 1 0.5 -0.5ZM18 9H19V10H18V9ZM19 9H20V10H19V9ZM20 9H21V10H20V9ZM22 9H23V10H22V9ZM24 9H25V10H24V9ZM12 10H13V11H12V10ZM14 10H15V10.5a0.5 0.5 0 0 1 -0.5 0.5H14.5a0.5 0.5 0 0 1 -0.5 -0.5V10ZM16 10H17V11H16V10ZM18 10H19V11H18V10ZM20 10H21V11H20V10ZM22 10H23V10.5a0.5 0.5 0 0 1 -0.5 0.5H22.5a0.5 0.5 0 0 1 -0.5 -0.5V10ZM24 10H25V11H24V10ZM12 11H13V12H12V11ZM13 11H13.5a0.5 0.5 0 0 1 0.5 0.5V11.5a0.5 0.5 0 0 1 -0.5 0.5H13V11ZM16 11H17V12H16V11ZM18 11H19V12H18.5a0.5 0.5 0 0 1 -0.5 -0.5V11ZM19 11H20V12H19V11ZM20 11H21V12H20V11ZM23.5 11H24V12H23.5a0.5 0.5 0 0 1 -0.5 -0.5V11.5a0.5 0.5 0 0 1 0.5 -0.5ZM24 11H25V12H24V11ZM6.5 12H7V13H6.5a0.5 0.5 0 0 1 -0.5 -0.5V12.5a0.5 0.5 0 0 1 0.5 -0.5ZM7 12H8V13H7V12ZM8 12H8.5a0.5 0.5 0 0 1 0.5 0.5V13H8V12ZM10.5 12H10.5a0.5 0.5 0 0 1 0.5 0.5V12.5a0.5 0.5 0 0 1 -0.5 0.5H10.5a0.5 0.5 0 0 1 -0.5 -0.5V12.5a0.5 0.5 0 0 1 0.5 -0.5ZM12 12H13V12.5a0.5 0.5 0 0 1 -0.5 0.5H12.5a0.5 0.5 0 0 1 -0.5 -0.5V12ZM15.5 12H16V13H15V12.5a0.5 0.5 0 0 1 0.5 -0.5ZM16 12H17V13H16V12ZM17 12H17.5a0.5 0.5 0 0 1 0.5 0.5V12.5a0.5 0.5 0 0 1 -0.5 0.5H17V12ZM19 12H20V13H19V12ZM20 12H21V13H20V12ZM22.5 12H22.5a0.5 0.5 0 0 1 0.5 0.5V12.5a0.5 0.5 0 0 1 -0.5 0.5H22.5a0.5 0.5 0 0 1 -0.5 -0.5V12.5a0.5 0.5 0 0 1 0.5 -0.5ZM24 12H25V13H24.5a0.5 0.5 0 0 1 -0.5 -0.5V12ZM25 12H26V13H25V12ZM26 12H27V13H26V12ZM27 12H27.5a0.5 0.5 0 0 1 0.5 0.5V13H27V12ZM30.5 12H31V13H30V12.5a0.5 0.5 0 0 1 0.5 -0.5ZM31 12H32V13H31V12ZM32 12H32.5a0.5 0.5 0 0 1 0.5 0.5V13H32V12ZM4.5 13H5V14H4.5a0.5 0.5 0 0 1 -0.5 -0.5V13.5a0.5 0.5 0 0 1 0.5 -0.5ZM5 13H5.5a0.5 0.5 0 0 1 0.5 0.5V13.5a0.5 0.5 0 0 1 -0.5 0.5H5V13ZM7 13H8V14H7V13ZM8 13H9V13.5a0.5 0.5 0 0 1 -0.5 0.5H8V13ZM15 13H16V13.5a0.5 0.5 0 0 1 -0.5 0.5H15.5a0.5 0.5 0 0 1 -0.5 -0.5V13ZM18.5 13H19V14H18.5a0.5 0.5 0 0 1 -0.5 -0.5V13.5a0.5 0.5 0 0 1 0.5 -0.5ZM19 13H20V14H19V13ZM20 13H21V13.5a0.5 0.5 0 0 1 -0.5 0.5H20V13ZM26 13H27V14H26V13ZM27 13H28V14H27V13ZM28 13H28.5a0.5 0.5 0 0 1 0.5 0.5V13.5a0.5 0.5 0 0 1 -0.5 0.5H28V13ZM30 13H31V13.5a0.5 0.5 0 0 1 -0.5 0.5H30.5a0.5 0.5 0 0 1 -0.5 -0.5V13ZM32 13H33V13.5a0.5 0.5 0 0 1 -0.5 0.5H32.5a0.5 0.5 0 0 1 -0.5 -0.5V13ZM6.5 14H7V15H6.5a0.5 0.5 0 0 1 -0.5 -0.5V14.5a0.5 0.5 0 0 1 0.5 -0.5ZM7 14H8V15H7V14ZM9.5 14H10V15H9V14.5a0.5 0.5 0 0 1 0.5 -0.5ZM10 14H10.5a0.5 0.5 0 0 1 0.5 0.5V14.5a0.5 0.5 0 0 1 -0.5 0.5H10V14ZM12.5 14H13V15H12.5a0.5 0.5 0 0 1 -0.5 -0.5V14.5a0.5 0.5 0 0 1 0.5 -0.5ZM13 14H13.5a0.5 0.5 0 0 1 0.5 0.5V15H13V14ZM24.5 14H25V15H24.5a0.5 0.5 0 0 1 -0.5 -0.5V14.5a0.5 0.5 0 0 1 0.5 -0.5ZM25 14H26V15H25V14ZM26 14H27V15H26V14ZM7 15H8V16H7V15ZM8 15H9V16H8V15ZM9 15H10V15.5a0.5 0.5 0 0 1 -0.5 0.5H9V15ZM11.5 15H11.5a0.5 0.5 0 0 1 0.5 0.5V16H11V15.5a0.5 0.5 0 0 1 0.5 -0.5ZM13 15H14V15.5a0.5 0.5 0 0 1 -0.5 0.5H13.5a0.5 0.5 0 0 1 -0.5 -0.5V15ZM25 15H26V16H25V15ZM26 15H27V16H26V15ZM27 15H27.5a0.5 0.5 0 0 1 0.5 0.5V16H27V15ZM29.5 15H29.5a0.5 0.5 0 0 1 0.5 0.5V15.5a0.5 0.5 0 0 1 -0.5 0.5H29.5a0.5 0.5 0 0 1 -0.5 -0.5V15.5a0.5 0.5 0 0 1 0.5 -0.5ZM31.5 15H31.5a0.5 0.5 0 0 1 0.5 0.5V16H31V15.5a0.5 0.5 0 0 1 0.5 -0.5ZM4.5 16H5V17H4V16.5a0.5 0.5 0 0 1 0.5 -0.5ZM5 16H5.5a0.5 0.5 0 0 1 0.5 0.5V17H5V16ZM7 16H8V17H7V16ZM8 16H9V16.5a0.5 0.5 0 0 1 -0.5 0.5H8V16ZM10.5 16H11V17H10.5a0.5 0.5 0 0 1 -0.5 -0.5V16.5a0.5 0.5 0 0 1 0.5 -0.5ZM11 16H12V17H11V16ZM12 16H12.5a0.5 0.5 0 0 1 0.5 0.5V16.5a0.5 0.5 0 0 1 -0.5 0.5H12V16ZM24.5 16H25V17H24V16.5a0.5 0.5 0 0 1 0.5 -0.5ZM25 16H26V17H25V16ZM27 16H28V16.5a0.5 0.5 0 0 1 -0.5 0.5H27.5a0.5 0.5 0 0 1 -0.5 -0.5V16ZM30.5 16H31V17H30.5a0.5 0.5 0 0 1 -0.5 -0.5V16.5a0.5 0.5 0 0 1 0.5 -0.5ZM31 16H32V17H31V16ZM32 16H32.5a0.5 0.5 0 0 1 0.5 0.5V17H32V16ZM4 17H5V18H4V17ZM5 17H6V18H5V17ZM7 17H8V17.5a0.5 0.5 0 0 1 -0.5 0.5H7.5a0.5 0.5 0 0 1 -0.5 -0.5V17ZM9.5 17H9.5a0.5 0.5 0 0 1 0.5 0.5V18H9V17.5a0.5 0.5 0 0 1 0.5 -0.5ZM13.5 17H13.5a0.5 0.5 0 0 1 0.5 0.5V17.5a0.5 0.5 0 0 1 -0.5 0.5H13.5a0.5 0.5 0 0 1 -0.5 -0.5V17.5a0.5 0.5 0 0 1 0.5 -0.5ZM23.5 17H24V18H23.5a0.5 0.5 0 0 1 -0.5 -0.5V17.5a0.5 0.5 0 0 1 0.5 -0.5ZM24 17H25V18H24V17ZM25 17H26V18H25V17ZM26 17H26.5a0.5 0.5 0 0 1 0.5 0.5V17.5a0.5 0.5 0 0 1 -0.5 0.5H26V17ZM28.5 17H29V18H28.5a0.5 0.5 0 0 1 -0.5 -0.5V17.5a0.5 0.5 0 0 1 0.5 -0.5ZM29 17H29.5a0.5 0.5 0 0 1 0.5 0.5V17.5a0.5 0.5 0 0 1 -0.5 0.5H29V17ZM31 17H32V18H31.5a0.5 0.5 0 0 1 -0.5 -0.5V17ZM32 17H33V17.5a0.5 0.5 0 0 1 -0.5 0.5H32V17ZM4 18H5V19H4.5a0.5 0.5 0 0 1 -0.5 -0.5V18ZM5 18H6V19H5V18ZM6 18H6.5a0.5 0.5 0 0 1 0.5 0.5V18.5a0.5 0.5 0 0 1 -0.5 0.5H6V18ZM8.5 18H9V19H8V18.5a0.5 0.5 0 0 1 0.5 -0.5ZM9 18H10V19H9V18ZM10 18H10.5a0.5 0.5 0 0 1 0.5 0.5V18.5a0.5 0.5 0 0 1 -0.5 0.5H10V18ZM24 18H25V19H24V18ZM25 18H26V19H25V18ZM27.5 18H27.5a0.5 0.5 0 0 1 0.5 0.5V18.5a0.5 0.5 0 0 1 -0.5 0.5H27.5a0.5 0.5 0 0 1 -0.5 -0.5V18.5a0.5 0.5 0 0 1 0.5 -0.5ZM8 19H9V20H8V19ZM9 19H10V19.5a0.5 0.5 0 0 1 -0.5 0.5H9V19ZM12.5 19H13V20H12.5a0.5 0.5 0 0 1 -0.5 -0.5V19.5a0.5 0.5 0 0 1 0.5 -0.5ZM13 19H13.5a0.5 0.5 0 0 1 0.5 0.5V19.5a0.5 0.5 0 0 1 -0.5 0.5H13V19ZM23.5 19H24V20H23.5a0.5 0.5 0 0 1 -0.5 -0.5V19.5a0.5 0.5 0 0 1 0.5 -0.5ZM24 19H25V20H24V19ZM25 19H26V20H25V19ZM26 19H26.5a0.5 0.5 0 0 1 0.5 0.5V19.5a0.5 0.5 0 0 1 -0.5 0.5H26V19ZM28.5 19H29V20H28.5a0.5 0.5 0 0 1 -0.5 -0.5V19.5a0.5 0.5 0 0 1 0.5 -0.5ZM29 19H29.5a0.5 0.5 0 0 1 0.5 0.5V20H29V19ZM32.5 19H32.5a0.5 0.5 0 0 1 0.5 0.5V19.5a0.5 0.5 0 0 1 -0.5 0.5H32.5a0.5 0.5 0 0 1 -0.5 -0.5V19.5a0.5 0.5 0 0 1 0.5 -0.5ZM4.5 20H5V21H4V20.5a0.5 0.5 0 0 1 0.5 -0.5ZM5 20H5.5a0.5 0.5 0 0 1 0.5 0.5V20.5a0.5 0.5 0 0 1 -0.5 0.5H5V20ZM7.5 20H8V21H7V20.5a0.5 0.5 0 0 1 0.5 -0.5ZM8 20H9V21H8V20ZM10.5 20H11V21H10.5a0.5 0.5 0 0 1 -0.5 -0.5V20.5a0.5 0.5 0 0 1 0.5 -0.5ZM11 20H11.5a0.5 0.5 0 0 1 0.5 0.5V20.5a0.5 0.5 0 0 1 -0.5 0.5H11V20ZM29 20H30V21H29.5a0.5 0.5 0 0 1 -0.5 -0.5V20ZM30 20H31V21H30V20ZM31 20H31.5a0.5 0.5 0 0 1 0.5 0.5V21H31V20ZM4 21H5V22H4V21ZM7 21H8V22H7.5a0.5 0.5 0 0 1 -0.5 -0.5V21ZM8 21H9V22H8V21ZM13.5 21H13.5a0.5 0.5 0 0 1 0.5 0.5V22H13V21.5a0.5 0.5 0 0 1 0.5 -0.5ZM24.5 21H25V22H24.5a0.5 0.5 0 0 1 -0.5 -0.5V21.5a0.5 0.5 0 0 1 0.5 -0.5ZM25 21H26V22H25V21ZM26 21H26.5a0.5 0.5 0 0 1 0.5 0.5V22H26V21ZM28.5 21H28.5a0.5 0.5 0 0 1 0.5 0.5V22H28V21.5a0.5 0.5 0 0 1 0.5 -0.5ZM30 21H31V22H30.5a0.5 0.5 0 0 1 -0.5 -0.5V21ZM31 21H32V22H31V21ZM32 21H32.5a0.5 0.5 0 0 1 0.5 0.5V21.5a0.5 0.5 0 0 1 -0.5 0.5H32V21ZM4 22H5V23H4V22ZM6.5 22H6.5a0.5 0.5 0 0 1 0.5 0.5V22.5a0.5 0.5 0 0 1 -0.5 0.5H6.5a0.5 0.5 0 0 1 -0.5 -0.5V22.5a0.5 0.5 0 0 1 0.5 -0.5ZM8 22H9V22.5a0.5 0.5 0 0 1 -0.5 0.5H8.5a0.5 0.5 0 0 1 -0.5 -0.5V22ZM10.5 22H11V23H10.5a0.5 0.5 0 0 1 -0.5 -0.5V22.5a0.5 0.5 0 0 1 0.5 -0.5ZM11 22H12V23H11V22ZM12 22H13V23H12V22ZM13 22H14V23H13V22ZM23.5 22H23.5a0.5 0.5 0 0 1 0.5 0.5V23H23V22.5a0.5 0.5 0 0 1 0.5 -0.5ZM26 22H27V23H26V22ZM28 22H29V23H28.5a0.5 0.5 0 0 1 -0.5 -0.5V22ZM29 22H29.5a0.5 0.5 0 0 1 0.5 0.5V23H29V22ZM4 23H5V24H4V23ZM7.5 23H7.5a0.5 0.5 0 0 1 0.5 0.5V24H7V23.5a0.5 0.5 0 0 1 0.5 -0.5ZM11 23H12V24H11V23ZM13 23H14V23.5a0.5 0.5 0 0 1 -0.5 0.5H13.5a0.5 0.5 0 0 1 -0.5 -0.5V23ZM16.5 23H16.5a0.5 0.5 0 0 1 0.5 0.5V24H16V23.5a0.5 0.5 0 0 1 0.5 -0.5ZM20.5 23H21V24H20.5a0.5 0.5 0 0 1 -0.5 -0.5V23.5a0.5 0.5 0 0 1 0.5 -0.5ZM21 23H22V24H21V23ZM22 23H23V24H22V23ZM23 23H24V24H23V23ZM24 23H24.5a0.5 0.5 0 0 1 0.5 0.5V24H24V23ZM26 23H27V24H26V23ZM29 23H30V24H29V23ZM31.5 23H31.5a0.5 0.5 0 0 1 0.5 0.5V23.5a0.5 0.5 0 0 1 -0.5 0.5H31.5a0.5 0.5 0 0 1 -0.5 -0.5V23.5a0.5 0.5 0 0 1 0.5 -0.5ZM4 24H5V24.5a0.5 0.5 0 0 1 -0.5 0.5H4.5a0.5 0.5 0 0 1 -0.5 -0.5V24ZM6.5 24H7V25H6.5a0.5 0.5 0 0 1 -0.5 -0.5V24.5a0.5 0.5 0 0 1 0.5 -0.5ZM7 24H8V25H7V24ZM8 24H8.5a0.5 0.5 0 0 1 0.5 0.5V24.5a0.5 0.5 0 0 1 -0.5 0.5H8V24ZM10.5 24H11V25H10.5a0.5 0.5 0 0 1 -0.5 -0.5V24.5a0.5 0.5 0 0 1 0.5 -0.5ZM11 24H12V24.5a0.5 0.5 0 0 1 -0.5 0.5H11V24ZM14.5 24H14.5a0.5 0.5 0 0 1 0.5 0.5V24.5a0.5 0.5 0 0 1 -0.5 0.5H14.5a0.5 0.5 0 0 1 -0.5 -0.5V24.5a0.5 0.5 0 0 1 0.5 -0.5ZM16 24H17V24.5a0.5 0.5 0 0 1 -0.5 0.5H16.5a0.5 0.5 0 0 1 -0.5 -0.5V24ZM23 24H24V25H23V24ZM24 24H25V25H24V24ZM25 24H26V25H25V24ZM26 24H27V25H26V24ZM27 24H28V25H27V24ZM28 24H29V25H28V24ZM29 24H30V25H29V24ZM30 24H30.5a0.5 0.5 0 0 1 0.5 0.5V24.5a0.5 0.5 0 0 1 -0.5 0.5H30V24ZM12.5 25H12.5a0.5 0.5 0 0 1 0.5 0.5V25.5a0.5 0.5 0 0 1 -0.5 0.5H12.5a0.5 0.5 0 0 1 -0.5 -0.5V25.5a0.5 0.5 0 0 1 0.5 -0.5ZM15.5 25H15.5a0.5 0.5 0 0 1 0.5 0.5V25.5a0.5 0.5 0 0 1 -0.5 0.5H15.5a0.5 0.5 0 0 1 -0.5 -0.5V25.5a0.5 0.5 0 0 1 0.5 -0.5ZM17.5 25H17.5a0.5 0.5 0 0 1 0.5 0.5V26H17V25.5a0.5 0.5 0 0 1 0.5 -0.5ZM19.5 25H19.5a0.5 0.5 0 0 1 0.5 0.5V26H19V25.5a0.5 0.5 0 0 1 0.5 -0.5ZM21.5 25H22V26H21V25.5a0.5 0.5 0 0 1 0.5 -0.5ZM22 25H23V26H22V25ZM23 25H24V26H23V25ZM24 25H25V26H24V25ZM28 25H29V26H28V25ZM29 25H30V25.5a0.5 0.5 0 0 1 -0.5 0.5H29V25ZM31.5 25H32V26H31.5a0.5 0.5 0 0 1 -0.5 -0.5V25.5a0.5 0.5 0 0 1 0.5 -0.5ZM32 25H32.5a0.5 0.5 0 0 1 0.5 0.5V25.5a0.5 0.5 0 0 1 -0.5 0.5H32V25ZM13.5 26H13.5a0.5 0.5 0 0 1 0.5 0.5V26.5a0.5 0.5 0 0 1 -0.5 0.5H13.5a0.5 0.5 0 0 1 -0.5 -0.5V26.5a0.5 0.5 0 0 1 0.5 -0.5ZM16.5 26H17V27H16.5a0.5 0.5 0 0 1 -0.5 -0.5V26.5a0.5 0.5 0 0 1 0.5 -0.5ZM17 26H18V27H17V26ZM18 26H19V27H18V26ZM19 26H20V26.5a0.5 0.5 0 0 1 -0.5 0.5H19V26ZM21 26H22V27H21.5a0.5 0.5 0 0 1 -0.5 -0.5V26ZM22 26H23V27H22V26ZM23 26H24V27H23V26ZM24 26H25V27H24V26ZM26.5 26H26.5a0.5 0.5 0 0 1 0.5 0.5V26.5a0.5 0.5 0 0 1 -0.5 0.5H26.5a0.5 0.5 0 0 1 -0.5 -0.5V26.5a0.5 0.5 0 0 1 0.5 -0.5ZM28 26H29V27H28V26ZM15.5 27H15.5a0.5 0.5 0 0 1 0.5 0.5V27.5a0.5 0.5 0 0 1 -0.5 0.5H15.5a0.5 0.5 0 0 1 -0.5 -0.5V27.5a0.5 0.5 0 0 1 0.5 -0.5ZM17 27H18V28H17V27ZM20.5 27H20.5a0.5 0.5 0 0 1 0.5 0.5V27.5a0.5 0.5 0 0 1 -0.5 0.5H20.5a0.5 0.5 0 0 1 -0.5 -0.5V27.5a0.5 0.5 0 0 1 0.5 -0.5ZM23 27H24V28H23.5a0.5 0.5 0 0 1 -0.5 -0.5V27ZM24 27H25V28H24V27ZM28 27H29V28H28V27ZM29 27H29.5a0.5 0.5 0 0 1 0.5 0.5V28H29V27ZM31.5 27H32V28H31.5a0.5 0.5 0 0 1 -0.5 -0.5V27.5a0.5 0.5 0 0 1 0.5 -0.5ZM32 27H32.5a0.5 0.5 0 0 1 0.5 0.5V28H32V27ZM12.5 28H12.5a0.5 0.5 0 0 1 0.5 0.5V29H12V28.5a0.5 0.5 0 0 1 0.5 -0.5ZM14.5 28H14.5a0.5 0.5 0 0 1 0.5 0.5V29H14V28.5a0.5 0.5 0 0 1 0.5 -0.5ZM17 28H18V29H17V28ZM19.5 28H19.5a0.5 0.5 0 0 1 0.5 0.5V29H19V28.5a0.5 0.5 0 0 1 0.5 -0.5ZM21.5 28H22V29H21V28.5a0.5 0.5 0 0 1 0.5 -0.5ZM22 28H22.5a0.5 0.5 0 0 1 0.5 0.5V29H22V28ZM24 28H25V29H24V28ZM25 28H26V29H25V28ZM26 28H27V29H26V28ZM27 28H28V29H27V28ZM28 28H29V29H28V28ZM29 28H30V29H29V28ZM30 28H30.5a0.5 0.5 0 0 1 0.5 0.5V28.5a0.5 0.5 0 0 1 -0.5 0.5H30V28ZM32 28H33V28.5a0.5 0.5 0 0 1 -0.5 0.5H32.5a0.5 0.5 0 0 1 -0.5 -0.5V28ZM12 29H13V30H12V29ZM13 29H14V30H13V29ZM14 29H15V30H14V29ZM15 29H15.5a0.5 0.5 0 0 1 0.5 0.5V30H15V29ZM17 29H18V30H17.5a0.5 0.5 0 0 1 -0.5 -0.5V29ZM18 29H19V30H18V29ZM19 29H20V29.5a0.5 0.5 0 0 1 -0.5 0.5H19V29ZM21 29H22V30H21V29ZM22 29H23V30H22V29ZM23 29H24V30H23V29ZM24 29H25V30H24V29ZM25 29H26V30H25V29ZM27 29H28V30H27V29ZM12 30H13V31H12.5a0.5 0.5 0 0 1 -0.5 -0.5V30ZM13 30H14V31H13V30ZM14 30H15V31H14V30ZM15 30H16V31H15V30ZM16 30H16.5a0.5 0.5 0 0 1 0.5 0.5V31H16V30ZM18 30H19V31H18V30ZM21 30H22V31H21V30ZM23 30H24V31H23.5a0.5 0.5 0 0 1 -0.5 -0.5V30ZM24 30H25V31H24V30ZM25 30H26V31H25V30ZM26 30H27V31H26V30ZM27 30H28V31H27V30ZM28 30H28.5a0.5 0.5 0 0 1 0.5 0.5V31H28V30ZM31.5 30H31.5a0.5 0.5 0 0 1 0.5 0.5V31H31V30.5a0.5 0.5 0 0 1 0.5 -0.5ZM13 31H14V32H13V31ZM16 31H17V32H16V31ZM17 31H18V32H17V31ZM18 31H19V32H18V31ZM20.5 31H21V32H20.5a0.5 0.5 0 0 1 -0.5 -0.5V31.5a0.5 0.5 0 0 1 0.5 -0.5ZM21 31H22V32H21V31ZM22 31H22.5a0.5 0.5 0 0 1 0.5 0.5V32H22V31ZM28 31H29V32H28V31ZM29 31H29.5a0.5 0.5 0 0 1 0.5 0.5V31.5a0.5 0.5 0 0 1 -0.5 0.5H29V31ZM31 31H32V31.5a0.5 0.5 0 0 1 -0.5 0.5H31.5a0.5 0.5 0 0 1 -0.5 -0.5V31ZM13 32H14V32.5a0.5 0.5 0 0 1 -0.5 0.5H13.5a0.5 0.5 0 0 1 -0.5 -0.5V32ZM16 32H17V32.5a0.5 0.5 0 0 1 -0.5 0.5H16.5a0.5 0.5 0 0 1 -0.5 -0.5V32ZM18 32H19V32.5a0.5 0.5 0 0 1 -0.5 0.5H18.5a0.5 0.5 0 0 1 -0.5 -0.5V32ZM22 32H23V32.5a0.5 0.5 0 0 1 -0.5 0.5H22.5a0.5 0.5 0 0 1 -0.5 -0.5V32ZM28 32H29V32.5a0.5 0.5 0 0 1 -0.5 0.5H28.5a0.5 0.5 0 0 1 -0.5 -0.5V32ZM30.5 32H30.5a0.5 0.5 0 0 1 0.5 0.5V32.5a0.5 0.5 0 0 1 -0.5 0.5H30.5a0.5 0.5 0 0 1 -0.5 -0.5V32.5a0.5 0.5 0 0 1 0.5 -0.5Z\" fill=\"#1a1a1a\"/><path d=\"M6.2 4H8.8a2.2 2.2 0 0 1 2.2 2.2V8.8a2.2 2.2 0 0 1 -2.2 2.2H6.2a2.2 2.2 0 0 1 -2.2 -2.2V6.2a2.2 2.2 0 0 1 2.2 -2.2ZM6.4 5H8.6a1.4 1.4 0 0 1 1.4 1.4V8.6a1.4 1.4 0 0 1 -1.4 1.4H6.4a1.4 1.4 0 0 1 -1.4 -1.4V6.4a1.4 1.4 0 0 1 1.4 -1.4ZM28.2 4H30.8a2.2 2.2 0 0 1 2.2 2.2V8.8a2.2 2.2 0 0 1 -2.2 2.2H28.2a2.2 2.2 0 0 1 -2.2 -2.2V6.2a2.2 2.2 0 0 1 2.2 -2.2ZM28.4 5H30.6a1.4 1.4 0 0 1 1.4 1.4V8.6a1.4 1.4 0 0 1 -1.4 1.4H28.4a1.4 1.4 0 0 1 -1.4 -1.4V6.4a1.4 1.4 0 0 1 1.4 -1.4ZM6.2 26H8.8a2.2 2.2 0 0 1 2.2 2.2V30.8a2.2 2.2 0 0 1 -2.2 2.2H6.2a2.2 2.2 0 0 1 -2.2 -2.2V28.2a2.2 2.2 0 0 1 2.2 -2.2ZM6.4 27H8.6a1.4 1.4 0 0 1 1.4 1.4V30.6a1.4 1.4 0 0 1 -1.4 1.4H6.4a1.4 1.4 0 0 1 -1.4 -1.4V28.4a1.4 1.4 0 0 1 1.4 -1.4Z\" fill=\"#b25f00\" fill-rule=\"evenodd\"/><path d=\"M7 6H8a1 1 0 0 1 1 1V8a1 1 0 0 1 -1 1H7a1 1 0 0 1 -1 -1V7a1 1 0 0 1 1 -1ZM29 6H30a1 1 0 0 1 1 1V8a1 1 0 0 1 -1 1H29a1 1 0 0 1 -1 -1V7a1 1 0 0 1 1 -1ZM7 28H8a1 1 0 0 1 1 1V30a1 1 0 0 1 -1 1H7a1 1 0 0 1 -1 -1V29a1 1 0 0 1 1 -1Z\" fill=\"#b25f00\"/><path d=\"M16 14.4H21a1.6 1.6 0 0 1 1.6 1.6V21a1.6 1.6 0 0 1 -1.6 1.6H16a1.6 1.6 0 0 1 -1.6 -1.6V16a1.6 1.6 0 0 1 1.6 -1.6Z\" fill=\"#ffffff\"/><path d=\"M18.5 18.5L18.512 18.499L18.524 18.497L18.536 18.493L18.547 18.487L18.558 18.48L18.567 18.471L18.576 18.461L18.584 18.449L18.59 18.437L18.595 18.423L18.599 18.408L18.601 18.393L18.601 18.377L18.599 18.36L18.596 18.343L18.591 18.326L18.584 18.309L18.575 18.293L18.564 18.276L18.551 18.26L18.536 18.245L18.52 18.231L18.501 18.218L18.482 18.207L18.46 18.196L18.437 18.188L18.413 18.181L18.387 18.176L18.361 18.173L18.333 18.173L18.305 18.174L18.276 18.178L18.247 18.185L18.218 18.193L18.189 18.205L18.16 18.219L18.132 18.236L18.104 18.255L18.078 18.276L18.052 18.301L18.028 18.327L18.006 18.356L17.985 18.388L17.967 18.421L17.95 18.457L17.937 18.494L17.925 18.533L17.917 18.574L17.911 18.616L17.908 18.659L17.909 18.702L17.913 18.747L17.92 18.792L17.931 18.837L17.945 18.882L17.962 18.926L17.984 18.97L18.008 19.013L18.036 19.054L18.068 19.095L18.103 19.133L18.141 19.169L18.182 19.203L18.227 19.235L18.274 19.263L18.324 19.289L18.376 19.311L18.43 19.33L18.487 19.345L18.545 19.356L18.604 19.363L18.665 19.366L18.727 19.365L18.789 19.359L18.852 19.349L18.914 19.334L18.976 19.314L19.037 19.29L19.097 19.262L19.156 19.228L19.213 19.191L19.267 19.148L19.319 19.102L19.369 19.051L19.415 18.997L19.458 18.939L19.497 18.877L19.532 18.812L19.563 18.743L19.589 18.672L19.61 18.599L19.627 18.524L19.638 18.446L19.644 18.368L19.644 18.288L19.639 18.208L19.628 18.127L19.612 18.046L19.589 17.966L19.561 17.887L19.527 17.81L19.487 17.734L19.442 17.661L19.391 17.59L19.335 17.522L19.274 17.458L19.208 17.397L19.137 17.341L19.062 17.289L18.983 17.242L18.9 17.2L18.813 17.164L18.724 17.134L18.631 17.11L18.537 17.092L18.44 17.08L18.343 17.075L18.244 17.077L18.145 17.086L18.046 17.102L17.947 17.125L17.85 17.154L17.753 17.191L17.659 17.235L17.568 17.285L17.479 17.342L17.394 17.406L17.313 17.475L17.236 17.551L17.164 17.633L17.098 17.72L17.037 17.812L16.982 17.908L16.934 18.009L16.892 18.114L16.857 18.222L16.83 18.333L16.81 18.447L16.798 18.562L16.794 18.679L16.798 18.797L16.811 18.915L16.831 19.033L16.86 19.149L16.897 19.265L16.942 19.378L16.995 19.489L17.056 19.596L17.125 19.7L17.201 19.799L17.284 19.894L17.374 19.983L17.471 20.067L17.574 20.144L17.683 20.214L17.797 20.277L17.915 20.332L18.038 20.38L18.165 20.419L18.295 20.449L18.428 20.471L18.562 20.484L18.698 20.487L18.835 20.481L18.972 20.465L19.108 20.44L19.243 20.406L19.376 20.362L19.507 20.309L19.634 20.247L19.758 20.175L19.877 20.095L19.991 20.006L20.099 19.91L20.201 19.805L20.296 19.693L20.383 19.574L20.463 19.449L20.535 19.318L20.597 19.181L20.65 19.04L20.694 18.895L20.728 18.746L20.752 18.594L20.765 18.441L20.768 18.286L20.761 18.13L20.742 17.974L20.713 17.819L20.673 17.666L20.622 17.515L20.561 17.367L20.49 17.223L20.408 17.083L20.316 16.949L20.215 16.82L20.105 16.698L19.987 16.583L19.86 16.477L19.725 16.378L19.583 16.289L19.435 16.209L19.281 16.139L19.121 16.08L18.958 16.031L18.79 15.993L18.619 15.967L18.447 15.953L18.272 15.95L18.098 15.959L17.923 15.98L17.749 16.014L17.578 16.059L17.409 16.116L17.243 16.185L17.082 16.266L16.926 16.358L16.776 16.46L16.633 16.573L16.497 16.697L16.37 16.83L16.251 16.971L16.141 17.122L16.042 17.28L15.954 17.445L15.876 17.617L15.81 17.794L15.756 17.977L15.715 18.163L15.686 18.353L15.671 18.544L15.668 18.738L15.679 18.932L15.703 19.125L15.74 19.318L15.79 19.508L15.854 19.695L15.931 19.878L16.02 20.056L16.121 20.228\" fill=\"none\" stroke=\"#fc8f1b\" stroke-width=\"0.565\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/></svg>"), format: "svg", width: 1.6cm)
      #v(2pt, weak: true)
      #text(size: 8pt, fill: gray)[chiph.re]]]]
    )
    #v(0.4em)
    // Identité et notes sur toute la largeur
    
    
    #v(0.3em)
    #line(length: 100%, stroke: 0.5pt + gray)
  ]
]

// Corrigé (numéros sur carré ambre)
#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, sticky: true, above: 3.5em, below: 1em)[
  #text(fill: rgb("#fc8f1b"), weight: "bold", size: 1.15em)[#smallcaps[Doubler, encore et encore]]
  #v(-0.6em)
  #line(length: 100%, stroke: 1.2pt + rgb("#fc8f1b"))
]

#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[1]],
    [#text(weight: "bold")[Plier une feuille jusqu'à la Lune \[guided\]]],
    []
  )
]
#[
// <polices-du-corrige>
#set text(font: "Shantell Sans", weight: "light")
#show math.equation: set text(font: "Chiphre Math")
// </polices-du-corrige>
#block(width: 100%, fill: rgb("#f0f0f0"), inset: 10pt, radius: 4pt, above: 0.5em)[
  #show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")
  #let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }
  #let ubu-calcul(it) = context { let m = query(selector(<ubu-coupure>).before(here())); let t = if m.len() == 0 { measure(it) } else { measure(width: m.last().value, it) }; let h = if page.flipped { page.width } else { page.height }; block(breakable: type(h) == length and t.height > 0.55 * h, it) }
  #let ubu-item(num, body, w: "a)", tete: none, avant: ()) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let d = 0.5em; let devant = []; for (m, l) in avant.rev() { let r = d + measure(m).width; devant = [#h(-r)#m#h(d)] + devant; d += measure(l).width + 0.5em }; let ligne(x) = [#h(-n)#devant#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }
  #let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }
  #let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }
  #let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }
  // ubumark: fin de l’en-tête
  #block(sticky: true, above: 0pt, below: 0pt)
  #v(0pt, weak: true)
  #context block(width: 100%, sticky: ubu-colle())[
  L'idée : à chaque pli, l'épaisseur double. Au début, cela semble peu. Mais des doublements répétés donnent très vite des nombres immenses.
  ]
  
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 1), "1)"),))[À chaque pli, l'épaisseur est multipliée par $2$. *On trouve *#{ show math.equation: set text(weight: "bold"); math.bold($u( 1 ) = 0","2$) };*, *#{ show math.equation: set text(weight: "bold"); math.bold($u( 2 ) = 0","4$) };* et *#{ show math.equation: set text(weight: "bold"); math.bold($u( 3 ) = 0","8$) };*.*]
  #ubu-item(numbering("a)", 2), w: "a)")[On passe d'un terme au suivant en multipliant toujours par $2$. *La suite *#{ show math.equation: set text(weight: "bold"); math.bold($u$) };* est géométrique, de raison *#{ show math.equation: set text(weight: "bold"); math.bold($2$) };*.* Ses termes sont strictement positifs et sa raison est plus grande que $1$ : *elle est croissante*.]
  #ubu-item(numbering("a)", 3), w: "a)")[Le premier terme est $u( 0 ) = 0","1$. Après $n$ plis, on a multiplié $n$ fois par $2$. *Donc *#{ show math.equation: set text(weight: "bold"); math.bold($u(n)=0","1 times 2^n$) };*.*]]
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 2), "1)"),))[$2^(10)=1 thin 024$. *Dix plis multiplient l'épaisseur par *#{ show math.equation: set text(weight: "bold"); math.bold($1 thin 000$) };* environ.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [On part de $0","1$ mm et on multiplie par $1 thin 000$ tous les dix plis.])[#ubu-item([•], w: "•")[Après $10$ plis : environ $100$ mm, c'est-à-dire #{ show math.equation: set text(weight: "bold"); math.bold($10$) };* cm*.]
  #ubu-item([•], w: "•")[Après $20$ plis : environ $100 thin 000$ mm, c'est-à-dire #{ show math.equation: set text(weight: "bold"); math.bold($100$) };* m*.]
  #ubu-item([•], w: "•")[Après $30$ plis : environ $100 thin 000 thin 000$ mm, c'est-à-dire #{ show math.equation: set text(weight: "bold"); math.bold($100$) };* km*.]]
  #ubu-item(numbering("a)", 3), w: "a)")[$u(20)=0","1 times 2^(20)=104 thin 857","6$. L'épaisseur est de $104 thin 857","6$ mm, *soit environ *#{ show math.equation: set text(weight: "bold"); math.bold($105$) };* m*. L'ordre de grandeur, $100$ m, était bon.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 3), w: "1)", tete: [La suite $u$ est croissante. Il suffit donc de trouver deux termes consécutifs qui encadrent la hauteur cherchée.])[#ubu-item(numbering("a)", 1), w: "a)")[À la calculatrice, $u(21) approx 209 thin 715$ et $u(22) approx 419 thin 430$. Donc $u(21)<330 thin 000$ et $u(22)>330 thin 000$. L'épaisseur est d'environ $210$ m après $21$ plis et $419$ m après $22$ plis. *Il faut *#{ show math.equation: set text(weight: "bold"); math.bold($22$) };* plis pour dépasser la tour Eiffel.*]
  #ubu-item(numbering("a)", 2), w: "a)")[$8 thin 849$ m est égal à $8 thin 849 thin 000$ mm. À la calculatrice, $u(26) approx 6 thin 710 thin 886$ et $u(27) approx 13 thin 421 thin 773$. Donc $u(26)<8 thin 849 thin 000$ et $u(27)>8 thin 849 thin 000$. L'épaisseur est d'environ $6 thin 711$ m après $26$ plis et $13 thin 422$ m après $27$ plis. *Il faut *#{ show math.equation: set text(weight: "bold"); math.bold($27$) };* plis pour dépasser l'Everest.*]
  #ubu-item(numbering("a)", 3), w: "a)")[À la calculatrice, $u(41) approx 2","199 times 10^(11)$ et $u(42) approx 4","398 times 10^(11)$. Donc $u(41)<3","844 times 10^(11)$ et $u(42)>3","844 times 10^(11)$. L'épaisseur est d'environ $219 thin 902$ km après $41$ plis et $439 thin 805$ km après $42$ plis. *Il faut *#{ show math.equation: set text(weight: "bold"); math.bold($42$) };* plis pour dépasser la Lune.*
  
  Après $41$ plis, on n'est qu'à un peu plus de la moitié du chemin. Le dernier pli fait tout le reste !]]
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 4), "1)"),))[À chaque pli, l'aire est divisée par $2$ : on passe d'un terme au suivant en multipliant toujours par $0","5$. *La suite *#{ show math.equation: set text(weight: "bold"); math.bold($v$) };* est géométrique, de raison *#{ show math.equation: set text(weight: "bold"); math.bold($0","5$) };*.* Ses termes sont strictement positifs et sa raison est plus petite que $1$ : *elle est décroissante*. Son premier terme est $v( 0 ) = 623","7$. *Donc *#{ show math.equation: set text(weight: "bold"); math.bold($v(n)=623","7 times 0","5^n$) };*.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [Après $7$ plis :])[#align(center)[#ubu-calcul[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$v(7)$], [$=$], [$623","7 times 0","5^7 approx 4","9$], [],
    [$u(7)$], [$=$], [$0","1 times 2^7=12","8$], []
  )]]
  
  *L'aire est d'environ *#{ show math.equation: set text(weight: "bold"); math.bold($4","9$) };* cm² et l'épaisseur est de *#{ show math.equation: set text(weight: "bold"); math.bold($12","8$) };* mm.*
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Après $10$ plis :
  ]
  
  #align(center)[#ubu-calcul[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$v(10)$], [$=$], [$623","7 times 0","5^(10) approx 0","6$], [],
    [$u(10)$], [$=$], [$0","1 times 2^(10)=102","4$], []
  )]]
  
  *L'aire est d'environ *#{ show math.equation: set text(weight: "bold"); math.bold($0","6$) };* cm² et l'épaisseur est de *#{ show math.equation: set text(weight: "bold"); math.bold($102","4$) };* mm, soit environ *#{ show math.equation: set text(weight: "bold"); math.bold($10","2$) };* cm.*]
  #ubu-item(numbering("a)", 3), w: "a)")[Après $10$ plis, la feuille serait plus petite qu'un carré de $1$ cm de côté, et haute de $10$ cm. *Il n'y a plus rien à plier : la feuille est bien trop petite et bien trop épaisse.* Le calcul reste juste, mais il décrit une feuille imaginaire.
  
  En 2002, l'Américaine Britney Gallivan, alors lycéenne, a réussi $12$ plis avec une très longue bande de papier. Avec du papier de $0","1$ mm, cela ferait $u(12)=0","1 times 2^(12)=409","6$ mm, soit environ $41$ cm d'épaisseur.]]
]
]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[2]],
    [#text(weight: "bold")[Plier une feuille jusqu'à la Lune \[autonomous\]]],
    []
  )
]
#[
// <polices-du-corrige>
#set text(font: "Shantell Sans", weight: "light")
#show math.equation: set text(font: "Chiphre Math")
// </polices-du-corrige>
#block(width: 100%, fill: rgb("#f0f0f0"), inset: 10pt, radius: 4pt, above: 0.5em)[
  #show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")
  #let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }
  #let ubu-calcul(it) = context { let m = query(selector(<ubu-coupure>).before(here())); let t = if m.len() == 0 { measure(it) } else { measure(width: m.last().value, it) }; let h = if page.flipped { page.width } else { page.height }; block(breakable: type(h) == length and t.height > 0.55 * h, it) }
  #let ubu-item(num, body, w: "a)", tete: none, avant: ()) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let d = 0.5em; let devant = []; for (m, l) in avant.rev() { let r = d + measure(m).width; devant = [#h(-r)#m#h(d)] + devant; d += measure(l).width + 0.5em }; let ligne(x) = [#h(-n)#devant#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }
  #let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }
  #let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }
  #let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }
  // ubumark: fin de l’en-tête
  #block(sticky: true, above: 0pt, below: 0pt)
  #v(0pt, weak: true)
  #context block(width: 100%, sticky: ubu-colle())[
  L'idée : à chaque pli, l'épaisseur double. Au début, cela semble peu. Mais des doublements répétés donnent très vite des nombres immenses.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)")[On passe d'un terme au suivant en multipliant toujours par $2$. *La suite *#{ show math.equation: set text(weight: "bold"); math.bold($u$) };* est géométrique, de raison *#{ show math.equation: set text(weight: "bold"); math.bold($2$) };*.* Son premier terme est $u( 0 ) = 0","1$. *Donc *#{ show math.equation: set text(weight: "bold"); math.bold($u(n)=0","1 times 2^n$) };*.*]
  #ubu-item(numbering("1)", 2), w: "1)")[$2^(10)=1 thin 024$ : dix plis multiplient l'épaisseur par $1 thin 000$ environ.
  
  Après $10$ plis, l'épaisseur est d'environ $100$ mm, *soit *#{ show math.equation: set text(weight: "bold"); math.bold($10$) };* cm*. Après $20$ plis, elle est encore $1 thin 000$ fois plus grande : environ $100 thin 000$ mm, *soit *#{ show math.equation: set text(weight: "bold"); math.bold($100$) };* m*.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 3), w: "1)", tete: [La suite $u$ est croissante, car ses termes sont strictement positifs et sa raison $2$ est plus grande que $1$. Il suffit donc de trouver deux termes consécutifs qui encadrent la longueur cherchée.])[#ubu-item(numbering("a)", 1), w: "a)")[$8 thin 849$ m est égal à $8 thin 849 thin 000$ mm. À la calculatrice, $u(26) approx 6 thin 710 thin 886$ et $u(27) approx 13 thin 421 thin 773$. Donc $u(26)<8 thin 849 thin 000$ et $u(27)>8 thin 849 thin 000$. *Il faut *#{ show math.equation: set text(weight: "bold"); math.bold($27$) };* plis pour dépasser l'Everest.* L'épaisseur passe alors d'environ $6 thin 711$ m à $13 thin 422$ m.]
  #ubu-item(numbering("a)", 2), w: "a)")[$384 thin 400$ km est égal à $384 thin 400 times 10^6=3","844 times 10^(11)$ mm. À la calculatrice, $u(41) approx 2","199 times 10^(11)$ et $u(42) approx 4","398 times 10^(11)$. Donc $u(41)<3","844 times 10^(11)$ et $u(42)>3","844 times 10^(11)$. *Il faut *#{ show math.equation: set text(weight: "bold"); math.bold($42$) };* plis pour dépasser la Lune.*
  
  Après $41$ plis, l'épaisseur est d'environ $219 thin 902$ km : on n'est qu'à un peu plus de la moitié du chemin. Le dernier pli fait tout le reste !]]
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 4), "1)"),))[L'aire de la feuille A4 est $21 times 29","7=623","7$ cm² : $v( 0 ) = 623","7$. À chaque pli, l'aire est divisée par $2$ : on passe d'un terme au suivant en multipliant toujours par $0","5$. La suite $v$ est géométrique, de raison $0","5$. *Donc *#{ show math.equation: set text(weight: "bold"); math.bold($v(n)=623","7 times 0","5^n$) };*.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [Après $10$ plis :])[#align(center)[#ubu-calcul[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$v(10)$], [$=$], [$623","7 times 0","5^(10) approx 0","6$], [],
    [$u(10)$], [$=$], [$0","1 times 2^(10)=102","4$], []
  )]]
  
  *L'aire serait d'environ *#{ show math.equation: set text(weight: "bold"); math.bold($0","6$) };* cm² et l'épaisseur de *#{ show math.equation: set text(weight: "bold"); math.bold($102","4$) };* mm, soit environ *#{ show math.equation: set text(weight: "bold"); math.bold($10","2$) };* cm.* La feuille serait plus petite qu'un carré de $1$ cm de côté, et haute de $10$ cm. *On ne peut donc pas plier une vraie feuille autant de fois que l'on veut : elle devient trop petite et trop épaisse.*
  
  En 2002, l'Américaine Britney Gallivan, alors lycéenne, a réussi $12$ plis avec une très longue bande de papier. Avec du papier de $0","1$ mm, cela ferait $u(12)=0","1 times 2^(12)=409","6$ mm, soit environ $41$ cm d'épaisseur.]]
]
]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[3]],
    [#text(weight: "bold")[Le nénuphar qui double chaque jour \[guided\]]],
    []
  )
]
#[
// <polices-du-corrige>
#set text(font: "Shantell Sans", weight: "light")
#show math.equation: set text(font: "Chiphre Math")
// </polices-du-corrige>
#block(width: 100%, fill: rgb("#f0f0f0"), inset: 10pt, radius: 4pt, above: 0.5em)[
  #show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")
  #let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }
  #let ubu-calcul(it) = context { let m = query(selector(<ubu-coupure>).before(here())); let t = if m.len() == 0 { measure(it) } else { measure(width: m.last().value, it) }; let h = if page.flipped { page.width } else { page.height }; block(breakable: type(h) == length and t.height > 0.55 * h, it) }
  #let ubu-item(num, body, w: "a)", tete: none, avant: ()) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let d = 0.5em; let devant = []; for (m, l) in avant.rev() { let r = d + measure(m).width; devant = [#h(-r)#m#h(d)] + devant; d += measure(l).width + 0.5em }; let ligne(x) = [#h(-n)#devant#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }
  #let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }
  #let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }
  #let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }
  // ubumark: fin de l’en-tête
  #block(sticky: true, above: 0pt, below: 0pt)
  #v(0pt, weak: true)
  #context block(width: 100%, sticky: ubu-colle())[
  L'idée : la surface double chaque jour. Donc la veille, elle était deux fois plus petite. Pour répondre, on remonte le temps.
  ]
  
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 1), "1)"),))[À la fin du 30e jour, le lac est couvert. La veille, la surface était deux fois plus petite. *Le nénuphar couvre la moitié du lac à la fin du 29e jour.*]
  #ubu-item(numbering("a)", 2), w: "a)")[Un jour plus tôt, c'est encore deux fois moins, et la moitié de la moitié est un quart. *Le nénuphar couvre le quart du lac à la fin du 28e jour.*]
  #ubu-item(numbering("a)", 3), w: "a)")[L'autre nénuphar grandit chaque jour de la même surface. Au bout de la moitié du temps, il a fait la moitié du travail : *il couvre la moitié du lac le 15e jour*.
  
  *À la question a), on risque de répondre « le 15e jour ».* On imagine alors une croissance régulière, comme celle d'une suite arithmétique. Mais ici, la surface double chaque jour : la croissance est exponentielle.]]
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 2), "1)"),))[Quand on recule d'un jour, la surface est divisée par $2$ : on passe d'un terme au suivant en multipliant toujours par $0","5$. *La suite *#{ show math.equation: set text(weight: "bold"); math.bold($v$) };* est géométrique, de raison *#{ show math.equation: set text(weight: "bold"); math.bold($0","5$) };*.* Son premier terme est $v( 0 ) = 1$. *Donc *#{ show math.equation: set text(weight: "bold"); math.bold($v(k)=0","5^k$) };*.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [Le 25e jour est $5$ jours avant le 30e :])[$ v(5)=0","5^5=frac(1, 32)=0","031 thin 25 $
  
  *Le nénuphar couvre *#{ show math.equation: set text(weight: "bold"); math.bold($display(frac(1, 32))$) };* du lac, soit environ *#{ show math.equation: set text(weight: "bold"); math.bold($3","1$) };* %.*]
  #ubu-item(numbering("a)", 3), w: "a)")[La suite $v$ est décroissante, car ses termes sont strictement positifs et sa raison $0","5$ est plus petite que $1$. À la calculatrice, $v(6) approx 0","0156$ et $v(7) approx 0","0078$. Donc $v(6)>0","01$ et $v(7)<0","01$. *Le plus petit entier est *#{ show math.equation: set text(weight: "bold"); math.bold($k = 7$) };*.*
  
  Sept jours avant le 30e, c'est le 23e jour. *À la fin du 23e jour, le nénuphar couvre moins de *#{ show math.equation: set text(weight: "bold"); math.bold($1$) };* % du lac.* Personne ne s'inquiète, et pourtant il ne reste qu'une semaine !
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Voici la part du lac couverte à la fin de chaque jour, du 22e au 30e.
  ]
  
  #import "@preview/cetz:0.3.0"
  
  #align(center, cetz.canvas({
    import cetz.draw: *
    // grille
    line((0, 0), (0, 4.875), stroke: 0.3pt + luma(205))
    line((0.65, 0), (0.65, 4.875), stroke: 0.3pt + luma(205))
    line((1.3, 0), (1.3, 4.875), stroke: 0.3pt + luma(205))
    line((1.95, 0), (1.95, 4.875), stroke: 0.3pt + luma(205))
    line((2.6, 0), (2.6, 4.875), stroke: 0.3pt + luma(205))
    line((3.25, 0), (3.25, 4.875), stroke: 0.3pt + luma(205))
    line((3.9, 0), (3.9, 4.875), stroke: 0.3pt + luma(205))
    line((4.55, 0), (4.55, 4.875), stroke: 0.3pt + luma(205))
    line((5.2, 0), (5.2, 4.875), stroke: 0.3pt + luma(205))
    line((5.85, 0), (5.85, 4.875), stroke: 0.3pt + luma(205))
    line((6.5, 0), (6.5, 4.875), stroke: 0.3pt + luma(205))
    line((0, 0), (6.5, 0), stroke: 0.3pt + luma(205))
    line((0, 0.443), (6.5, 0.443), stroke: 0.3pt + luma(205))
    line((0, 0.886), (6.5, 0.886), stroke: 0.3pt + luma(205))
    line((0, 1.33), (6.5, 1.33), stroke: 0.3pt + luma(205))
    line((0, 1.773), (6.5, 1.773), stroke: 0.3pt + luma(205))
    line((0, 2.216), (6.5, 2.216), stroke: 0.3pt + luma(205))
    line((0, 2.659), (6.5, 2.659), stroke: 0.3pt + luma(205))
    line((0, 3.102), (6.5, 3.102), stroke: 0.3pt + luma(205))
    line((0, 3.545), (6.5, 3.545), stroke: 0.3pt + luma(205))
    line((0, 3.989), (6.5, 3.989), stroke: 0.3pt + luma(205))
    line((0, 4.432), (6.5, 4.432), stroke: 0.3pt + luma(205))
    line((0, 4.875), (6.5, 4.875), stroke: 0.3pt + luma(205))
    // axes
    line((0, 0), (6.85, 0), stroke: 0.6pt, mark: (end: ">", fill: black))
    line((0, 0), (0, 5.225), stroke: 0.6pt, mark: (end: ">", fill: black))
    // titre axe x
    content((6.5, 0.08), anchor: "south-east", text(size: 7.5pt, "jour"))
    // titre axe y
    content((0.1, 5.175), anchor: "south-west", text(size: 7.5pt, "part du lac (%)"))
    // graduations
    line((0, -0.06), (0, 0.06), stroke: 0.5pt)
    line((0.65, -0.06), (0.65, 0.06), stroke: 0.5pt)
    line((1.3, -0.06), (1.3, 0.06), stroke: 0.5pt)
    line((1.95, -0.06), (1.95, 0.06), stroke: 0.5pt)
    line((2.6, -0.06), (2.6, 0.06), stroke: 0.5pt)
    line((3.25, -0.06), (3.25, 0.06), stroke: 0.5pt)
    line((3.9, -0.06), (3.9, 0.06), stroke: 0.5pt)
    line((4.55, -0.06), (4.55, 0.06), stroke: 0.5pt)
    line((5.2, -0.06), (5.2, 0.06), stroke: 0.5pt)
    line((5.85, -0.06), (5.85, 0.06), stroke: 0.5pt)
    line((6.5, -0.06), (6.5, 0.06), stroke: 0.5pt)
    line((-0.06, 0), (0.06, 0), stroke: 0.5pt)
    line((-0.06, 0.443), (0.06, 0.443), stroke: 0.5pt)
    line((-0.06, 0.886), (0.06, 0.886), stroke: 0.5pt)
    line((-0.06, 1.33), (0.06, 1.33), stroke: 0.5pt)
    line((-0.06, 1.773), (0.06, 1.773), stroke: 0.5pt)
    line((-0.06, 2.216), (0.06, 2.216), stroke: 0.5pt)
    line((-0.06, 2.659), (0.06, 2.659), stroke: 0.5pt)
    line((-0.06, 3.102), (0.06, 3.102), stroke: 0.5pt)
    line((-0.06, 3.545), (0.06, 3.545), stroke: 0.5pt)
    line((-0.06, 3.989), (0.06, 3.989), stroke: 0.5pt)
    line((-0.06, 4.432), (0.06, 4.432), stroke: 0.5pt)
    line((-0.06, 4.875), (0.06, 4.875), stroke: 0.5pt)
    // nombres
    content((0, -0.1), anchor: "north", text(size: 6.5pt, stroke: 2.2pt + white)[21])
    content((0, -0.1), anchor: "north", text(size: 6.5pt)[21])
    content((0.65, -0.1), anchor: "north", text(size: 6.5pt, stroke: 2.2pt + white)[22])
    content((0.65, -0.1), anchor: "north", text(size: 6.5pt)[22])
    content((1.3, -0.1), anchor: "north", text(size: 6.5pt, stroke: 2.2pt + white)[23])
    content((1.3, -0.1), anchor: "north", text(size: 6.5pt)[23])
    content((1.95, -0.1), anchor: "north", text(size: 6.5pt, stroke: 2.2pt + white)[24])
    content((1.95, -0.1), anchor: "north", text(size: 6.5pt)[24])
    content((2.6, -0.1), anchor: "north", text(size: 6.5pt, stroke: 2.2pt + white)[25])
    content((2.6, -0.1), anchor: "north", text(size: 6.5pt)[25])
    content((3.25, -0.1), anchor: "north", text(size: 6.5pt, stroke: 2.2pt + white)[26])
    content((3.25, -0.1), anchor: "north", text(size: 6.5pt)[26])
    content((3.9, -0.1), anchor: "north", text(size: 6.5pt, stroke: 2.2pt + white)[27])
    content((3.9, -0.1), anchor: "north", text(size: 6.5pt)[27])
    content((4.55, -0.1), anchor: "north", text(size: 6.5pt, stroke: 2.2pt + white)[28])
    content((4.55, -0.1), anchor: "north", text(size: 6.5pt)[28])
    content((5.2, -0.1), anchor: "north", text(size: 6.5pt, stroke: 2.2pt + white)[29])
    content((5.2, -0.1), anchor: "north", text(size: 6.5pt)[29])
    content((5.85, -0.1), anchor: "north", text(size: 6.5pt, stroke: 2.2pt + white)[30])
    content((5.85, -0.1), anchor: "north", text(size: 6.5pt)[30])
    content((6.5, -0.1), anchor: "north", text(size: 6.5pt, stroke: 2.2pt + white)[31])
    content((6.5, -0.1), anchor: "north", text(size: 6.5pt)[31])
    content((-0.1, 0), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[0])
    content((-0.1, 0), anchor: "east", text(size: 6.5pt)[0])
    content((-0.1, 0.443), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[10])
    content((-0.1, 0.443), anchor: "east", text(size: 6.5pt)[10])
    content((-0.1, 0.886), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[20])
    content((-0.1, 0.886), anchor: "east", text(size: 6.5pt)[20])
    content((-0.1, 1.33), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[30])
    content((-0.1, 1.33), anchor: "east", text(size: 6.5pt)[30])
    content((-0.1, 1.773), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[40])
    content((-0.1, 1.773), anchor: "east", text(size: 6.5pt)[40])
    content((-0.1, 2.216), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[50])
    content((-0.1, 2.216), anchor: "east", text(size: 6.5pt)[50])
    content((-0.1, 2.659), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[60])
    content((-0.1, 2.659), anchor: "east", text(size: 6.5pt)[60])
    content((-0.1, 3.102), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[70])
    content((-0.1, 3.102), anchor: "east", text(size: 6.5pt)[70])
    content((-0.1, 3.545), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[80])
    content((-0.1, 3.545), anchor: "east", text(size: 6.5pt)[80])
    content((-0.1, 3.989), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[90])
    content((-0.1, 3.989), anchor: "east", text(size: 6.5pt)[90])
    content((-0.1, 4.432), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[100])
    content((-0.1, 4.432), anchor: "east", text(size: 6.5pt)[100])
    content((-0.1, 4.875), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[110])
    content((-0.1, 4.875), anchor: "east", text(size: 6.5pt)[110])
    // terme w
    circle((0.65, 0.017), radius: 0.06, fill: rgb("#2563eb"), stroke: none)
    // terme w
    circle((1.3, 0.035), radius: 0.06, fill: rgb("#2563eb"), stroke: none)
    // terme w
    circle((1.95, 0.069), radius: 0.06, fill: rgb("#2563eb"), stroke: none)
    // terme w
    circle((2.6, 0.138), radius: 0.06, fill: rgb("#2563eb"), stroke: none)
    // terme w
    circle((3.25, 0.277), radius: 0.06, fill: rgb("#2563eb"), stroke: none)
    // terme w
    circle((3.9, 0.554), radius: 0.06, fill: rgb("#2563eb"), stroke: none)
    // terme w
    circle((4.55, 1.108), radius: 0.06, fill: rgb("#2563eb"), stroke: none)
    // terme w
    circle((5.2, 2.216), radius: 0.06, fill: rgb("#2563eb"), stroke: none)
    // terme w
    circle((5.85, 4.432), radius: 0.06, fill: rgb("#2563eb"), stroke: none)
  }))
  
  Presque tout se passe dans les derniers jours.]]
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 3), "1)"),))[Avec deux nénuphars au départ, la surface est chaque jour deux fois plus grande que dans la devinette. C'est comme si l'on avait un jour d'avance. *Le lac est couvert à la fin du 29e jour.* On ne gagne qu'un seul jour !]
  #ubu-item(numbering("a)", 2), w: "a)")[À la fin du 30e jour, le nénuphar couvre la moitié du grand lac. Il double encore une fois. *Le grand lac est couvert à la fin du 31e jour.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 3), w: "a)", tete: [À la fin du 30e jour, le nénuphar couvre un millième du lac. Sa surface doit encore être multipliée par $1 thin 000$. On cherche donc une puissance de $2$ :])[#align(center)[#ubu-calcul[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$2^9$], [$=$], [$512<1 thin 000$], [],
    [$2^(10)$], [$=$], [$1 thin 024>1 thin 000$], []
  )]]
  
  Neuf jours de plus ne suffisent pas, dix jours suffisent. *Le lac est couvert au cours du 40e jour.* Un lac $1 thin 000$ fois plus grand ne donne que $10$ jours de plus.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 4), "1)"),), tete: [À la fin du 28e jour, le nénuphar couvre le quart du lac. On en laisse le quart :])[$ frac(1, 4) times frac(1, 4)=frac(1, 16) $
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Ensuite, la part couverte double chaque jour.
  ]
  
  #table(
    columns: 6,
    align: (left, left, left, left, left, left),
    table.header([*Jour*], [*$28$*], [*$29$*], [*$30$*], [*$31$*], [*$32$*]),
    [Part du lac], [$1/16$], [$1/8$], [$1/4$], [$1/2$], [$1$]
  )
  
  *Le lac est couvert à la fin du 32e jour. On n'a gagné que *#{ show math.equation: set text(weight: "bold"); math.bold($2$) };* jours.*]
  #ubu-item(numbering("a)", 2), w: "a)")[Doubler, c'est multiplier par $2$. Enlever $40$ %, c'est garder $60$ %, donc multiplier par $0","6$. Or $2 times 0","6=1","2$. *D'un soir à l'autre, la surface est multipliée par *#{ show math.equation: set text(weight: "bold"); math.bold($1","2$) };* : le nénuphar gagne encore *#{ show math.equation: set text(weight: "bold"); math.bold($20$) };* % par jour.* Il grandit moins vite, mais il finira par couvrir le lac.]
  #ubu-item(numbering("a)", 3), w: "a)")[Enlever $60$ %, c'est multiplier par $0","4$. Or $2 times 0","4=0","8$. *D'un soir à l'autre, la surface est multipliée par *#{ show math.equation: set text(weight: "bold"); math.bold($0","8$) };* : le nénuphar perd *#{ show math.equation: set text(weight: "bold"); math.bold($20$) };* % par jour.* Cette fois, il recule.
  
  Pour une surface stable, il faut enlever chaque soir ce qui a poussé dans la journée, c'est-à-dire la moitié : $2 times 0","5=1$. *Il faut arracher *#{ show math.equation: set text(weight: "bold"); math.bold($50$) };* % de la surface chaque soir.*]]
]
]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[4]],
    [#text(weight: "bold")[Le nénuphar qui double chaque jour \[autonomous\]]],
    []
  )
]
#[
// <polices-du-corrige>
#set text(font: "Shantell Sans", weight: "light")
#show math.equation: set text(font: "Chiphre Math")
// </polices-du-corrige>
#block(width: 100%, fill: rgb("#f0f0f0"), inset: 10pt, radius: 4pt, above: 0.5em)[
  #show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")
  #let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }
  #let ubu-calcul(it) = context { let m = query(selector(<ubu-coupure>).before(here())); let t = if m.len() == 0 { measure(it) } else { measure(width: m.last().value, it) }; let h = if page.flipped { page.width } else { page.height }; block(breakable: type(h) == length and t.height > 0.55 * h, it) }
  #let ubu-item(num, body, w: "a)", tete: none, avant: ()) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let d = 0.5em; let devant = []; for (m, l) in avant.rev() { let r = d + measure(m).width; devant = [#h(-r)#m#h(d)] + devant; d += measure(l).width + 0.5em }; let ligne(x) = [#h(-n)#devant#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }
  #let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }
  #let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }
  #let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }
  // ubumark: fin de l’en-tête
  #block(sticky: true, above: 0pt, below: 0pt)
  #v(0pt, weak: true)
  #context block(width: 100%, sticky: ubu-colle())[
  L'idée : la surface double chaque jour. Donc la veille, elle était deux fois plus petite. Pour répondre, on remonte le temps.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)")[À la fin du 30e jour, le lac est couvert. La veille, la surface était deux fois plus petite. *Le nénuphar couvre la moitié du lac à la fin du 29e jour.* On répond souvent « le 15e jour », car on imagine que la surface augmente chaque jour de la même quantité. Ce n'est pas le cas ici : elle double.]
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 2), "1)"),))[Quand on recule d'un jour, la surface est divisée par $2$ : on passe d'un terme au suivant en multipliant toujours par $0","5$. *La suite *#{ show math.equation: set text(weight: "bold"); math.bold($v$) };* est géométrique, de raison *#{ show math.equation: set text(weight: "bold"); math.bold($0","5$) };*.* Son premier terme est $v( 0 ) = 1$. *Donc *#{ show math.equation: set text(weight: "bold"); math.bold($v(k)=0","5^k$) };*.*]
  #ubu-item(numbering("a)", 2), w: "a)")[La suite $v$ est décroissante, car ses termes sont strictement positifs et sa raison $0","5$ est plus petite que $1$. À la calculatrice, $v(6) approx 0","0156$ et $v(7) approx 0","0078$. Donc $v(6)>0","01$ et $v(7)<0","01$.
  
  Sept jours avant le 30e, c'est le 23e jour : le nénuphar couvre environ $0","8$ % du lac. Le lendemain, il en couvre environ $1","6$ %. *Il dépasse *#{ show math.equation: set text(weight: "bold"); math.bold($1$) };* % du lac pour la première fois à la fin du 24e jour.*
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Pendant $23$ jours, le nénuphar passe presque inaperçu. Une semaine plus tard, il couvre tout le lac !
  ]
  
  #import "@preview/cetz:0.3.0"
  
  #align(center, cetz.canvas({
    import cetz.draw: *
    // grille
    line((0, 0), (0, 4.875), stroke: 0.3pt + luma(205))
    line((0.65, 0), (0.65, 4.875), stroke: 0.3pt + luma(205))
    line((1.3, 0), (1.3, 4.875), stroke: 0.3pt + luma(205))
    line((1.95, 0), (1.95, 4.875), stroke: 0.3pt + luma(205))
    line((2.6, 0), (2.6, 4.875), stroke: 0.3pt + luma(205))
    line((3.25, 0), (3.25, 4.875), stroke: 0.3pt + luma(205))
    line((3.9, 0), (3.9, 4.875), stroke: 0.3pt + luma(205))
    line((4.55, 0), (4.55, 4.875), stroke: 0.3pt + luma(205))
    line((5.2, 0), (5.2, 4.875), stroke: 0.3pt + luma(205))
    line((5.85, 0), (5.85, 4.875), stroke: 0.3pt + luma(205))
    line((6.5, 0), (6.5, 4.875), stroke: 0.3pt + luma(205))
    line((0, 0), (6.5, 0), stroke: 0.3pt + luma(205))
    line((0, 0.443), (6.5, 0.443), stroke: 0.3pt + luma(205))
    line((0, 0.886), (6.5, 0.886), stroke: 0.3pt + luma(205))
    line((0, 1.33), (6.5, 1.33), stroke: 0.3pt + luma(205))
    line((0, 1.773), (6.5, 1.773), stroke: 0.3pt + luma(205))
    line((0, 2.216), (6.5, 2.216), stroke: 0.3pt + luma(205))
    line((0, 2.659), (6.5, 2.659), stroke: 0.3pt + luma(205))
    line((0, 3.102), (6.5, 3.102), stroke: 0.3pt + luma(205))
    line((0, 3.545), (6.5, 3.545), stroke: 0.3pt + luma(205))
    line((0, 3.989), (6.5, 3.989), stroke: 0.3pt + luma(205))
    line((0, 4.432), (6.5, 4.432), stroke: 0.3pt + luma(205))
    line((0, 4.875), (6.5, 4.875), stroke: 0.3pt + luma(205))
    // axes
    line((0, 0), (6.85, 0), stroke: 0.6pt, mark: (end: ">", fill: black))
    line((0, 0), (0, 5.225), stroke: 0.6pt, mark: (end: ">", fill: black))
    // titre axe x
    content((6.5, 0.08), anchor: "south-east", text(size: 7.5pt, "jour"))
    // titre axe y
    content((0.1, 5.175), anchor: "south-west", text(size: 7.5pt, "part du lac (%)"))
    // graduations
    line((0, -0.06), (0, 0.06), stroke: 0.5pt)
    line((0.65, -0.06), (0.65, 0.06), stroke: 0.5pt)
    line((1.3, -0.06), (1.3, 0.06), stroke: 0.5pt)
    line((1.95, -0.06), (1.95, 0.06), stroke: 0.5pt)
    line((2.6, -0.06), (2.6, 0.06), stroke: 0.5pt)
    line((3.25, -0.06), (3.25, 0.06), stroke: 0.5pt)
    line((3.9, -0.06), (3.9, 0.06), stroke: 0.5pt)
    line((4.55, -0.06), (4.55, 0.06), stroke: 0.5pt)
    line((5.2, -0.06), (5.2, 0.06), stroke: 0.5pt)
    line((5.85, -0.06), (5.85, 0.06), stroke: 0.5pt)
    line((6.5, -0.06), (6.5, 0.06), stroke: 0.5pt)
    line((-0.06, 0), (0.06, 0), stroke: 0.5pt)
    line((-0.06, 0.443), (0.06, 0.443), stroke: 0.5pt)
    line((-0.06, 0.886), (0.06, 0.886), stroke: 0.5pt)
    line((-0.06, 1.33), (0.06, 1.33), stroke: 0.5pt)
    line((-0.06, 1.773), (0.06, 1.773), stroke: 0.5pt)
    line((-0.06, 2.216), (0.06, 2.216), stroke: 0.5pt)
    line((-0.06, 2.659), (0.06, 2.659), stroke: 0.5pt)
    line((-0.06, 3.102), (0.06, 3.102), stroke: 0.5pt)
    line((-0.06, 3.545), (0.06, 3.545), stroke: 0.5pt)
    line((-0.06, 3.989), (0.06, 3.989), stroke: 0.5pt)
    line((-0.06, 4.432), (0.06, 4.432), stroke: 0.5pt)
    line((-0.06, 4.875), (0.06, 4.875), stroke: 0.5pt)
    // nombres
    content((0, -0.1), anchor: "north", text(size: 6.5pt, stroke: 2.2pt + white)[21])
    content((0, -0.1), anchor: "north", text(size: 6.5pt)[21])
    content((0.65, -0.1), anchor: "north", text(size: 6.5pt, stroke: 2.2pt + white)[22])
    content((0.65, -0.1), anchor: "north", text(size: 6.5pt)[22])
    content((1.3, -0.1), anchor: "north", text(size: 6.5pt, stroke: 2.2pt + white)[23])
    content((1.3, -0.1), anchor: "north", text(size: 6.5pt)[23])
    content((1.95, -0.1), anchor: "north", text(size: 6.5pt, stroke: 2.2pt + white)[24])
    content((1.95, -0.1), anchor: "north", text(size: 6.5pt)[24])
    content((2.6, -0.1), anchor: "north", text(size: 6.5pt, stroke: 2.2pt + white)[25])
    content((2.6, -0.1), anchor: "north", text(size: 6.5pt)[25])
    content((3.25, -0.1), anchor: "north", text(size: 6.5pt, stroke: 2.2pt + white)[26])
    content((3.25, -0.1), anchor: "north", text(size: 6.5pt)[26])
    content((3.9, -0.1), anchor: "north", text(size: 6.5pt, stroke: 2.2pt + white)[27])
    content((3.9, -0.1), anchor: "north", text(size: 6.5pt)[27])
    content((4.55, -0.1), anchor: "north", text(size: 6.5pt, stroke: 2.2pt + white)[28])
    content((4.55, -0.1), anchor: "north", text(size: 6.5pt)[28])
    content((5.2, -0.1), anchor: "north", text(size: 6.5pt, stroke: 2.2pt + white)[29])
    content((5.2, -0.1), anchor: "north", text(size: 6.5pt)[29])
    content((5.85, -0.1), anchor: "north", text(size: 6.5pt, stroke: 2.2pt + white)[30])
    content((5.85, -0.1), anchor: "north", text(size: 6.5pt)[30])
    content((6.5, -0.1), anchor: "north", text(size: 6.5pt, stroke: 2.2pt + white)[31])
    content((6.5, -0.1), anchor: "north", text(size: 6.5pt)[31])
    content((-0.1, 0), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[0])
    content((-0.1, 0), anchor: "east", text(size: 6.5pt)[0])
    content((-0.1, 0.443), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[10])
    content((-0.1, 0.443), anchor: "east", text(size: 6.5pt)[10])
    content((-0.1, 0.886), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[20])
    content((-0.1, 0.886), anchor: "east", text(size: 6.5pt)[20])
    content((-0.1, 1.33), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[30])
    content((-0.1, 1.33), anchor: "east", text(size: 6.5pt)[30])
    content((-0.1, 1.773), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[40])
    content((-0.1, 1.773), anchor: "east", text(size: 6.5pt)[40])
    content((-0.1, 2.216), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[50])
    content((-0.1, 2.216), anchor: "east", text(size: 6.5pt)[50])
    content((-0.1, 2.659), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[60])
    content((-0.1, 2.659), anchor: "east", text(size: 6.5pt)[60])
    content((-0.1, 3.102), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[70])
    content((-0.1, 3.102), anchor: "east", text(size: 6.5pt)[70])
    content((-0.1, 3.545), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[80])
    content((-0.1, 3.545), anchor: "east", text(size: 6.5pt)[80])
    content((-0.1, 3.989), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[90])
    content((-0.1, 3.989), anchor: "east", text(size: 6.5pt)[90])
    content((-0.1, 4.432), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[100])
    content((-0.1, 4.432), anchor: "east", text(size: 6.5pt)[100])
    content((-0.1, 4.875), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[110])
    content((-0.1, 4.875), anchor: "east", text(size: 6.5pt)[110])
    // terme w
    circle((0.65, 0.017), radius: 0.06, fill: rgb("#2563eb"), stroke: none)
    // terme w
    circle((1.3, 0.035), radius: 0.06, fill: rgb("#2563eb"), stroke: none)
    // terme w
    circle((1.95, 0.069), radius: 0.06, fill: rgb("#2563eb"), stroke: none)
    // terme w
    circle((2.6, 0.138), radius: 0.06, fill: rgb("#2563eb"), stroke: none)
    // terme w
    circle((3.25, 0.277), radius: 0.06, fill: rgb("#2563eb"), stroke: none)
    // terme w
    circle((3.9, 0.554), radius: 0.06, fill: rgb("#2563eb"), stroke: none)
    // terme w
    circle((4.55, 1.108), radius: 0.06, fill: rgb("#2563eb"), stroke: none)
    // terme w
    circle((5.2, 2.216), radius: 0.06, fill: rgb("#2563eb"), stroke: none)
    // terme w
    circle((5.85, 4.432), radius: 0.06, fill: rgb("#2563eb"), stroke: none)
  }))]]
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 3), "1)"),))[Avec deux nénuphars au départ, la surface est chaque jour deux fois plus grande que dans la devinette. C'est comme si l'on avait un jour d'avance. *Le lac est couvert à la fin du 29e jour.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [À la fin du 30e jour, le nénuphar couvre un millième du lac. Sa surface doit encore être multipliée par $1 thin 000$. On cherche donc une puissance de $2$ :])[#align(center)[#ubu-calcul[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$2^9$], [$=$], [$512<1 thin 000$], [],
    [$2^(10)$], [$=$], [$1 thin 024>1 thin 000$], []
  )]]
  
  Neuf jours de plus ne suffisent pas, dix jours suffisent. *Le lac est couvert au cours du 40e jour.* Un lac $1 thin 000$ fois plus grand ne donne que $10$ jours de plus.]]
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 4), "1)"),))[Doubler, c'est multiplier par $2$. Enlever $40$ %, c'est garder $60$ %, donc multiplier par $0","6$. Or $2 times 0","6=1","2$. *D'un soir à l'autre, la surface est multipliée par *#{ show math.equation: set text(weight: "bold"); math.bold($1","2$) };* : le nénuphar gagne encore *#{ show math.equation: set text(weight: "bold"); math.bold($20$) };* % par jour.* Il finira par couvrir le lac.]
  #ubu-item(numbering("a)", 2), w: "a)")[Enlever $60$ %, c'est multiplier par $0","4$. Or $2 times 0","4=0","8$. *D'un soir à l'autre, la surface est multipliée par *#{ show math.equation: set text(weight: "bold"); math.bold($0","8$) };* : le nénuphar perd *#{ show math.equation: set text(weight: "bold"); math.bold($20$) };* % par jour.* Cette fois, il recule.]
  #ubu-item(numbering("a)", 3), w: "a)")[Il faut enlever chaque soir ce qui a poussé dans la journée, c'est-à-dire la moitié : $2 times 0","5=1$. *Il faut arracher *#{ show math.equation: set text(weight: "bold"); math.bold($50$) };* % de la surface chaque soir.*]]
]
]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[5]],
    [#text(weight: "bold")[Combien d'ancêtres il y a mille ans ? \[guided\]]],
    []
  )
]
#[
// <polices-du-corrige>
#set text(font: "Shantell Sans", weight: "light")
#show math.equation: set text(font: "Chiphre Math")
// </polices-du-corrige>
#block(width: 100%, fill: rgb("#f0f0f0"), inset: 10pt, radius: 4pt, above: 0.5em)[
  #show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")
  #let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }
  #let ubu-calcul(it) = context { let m = query(selector(<ubu-coupure>).before(here())); let t = if m.len() == 0 { measure(it) } else { measure(width: m.last().value, it) }; let h = if page.flipped { page.width } else { page.height }; block(breakable: type(h) == length and t.height > 0.55 * h, it) }
  #let ubu-item(num, body, w: "a)", tete: none, avant: ()) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let d = 0.5em; let devant = []; for (m, l) in avant.rev() { let r = d + measure(m).width; devant = [#h(-r)#m#h(d)] + devant; d += measure(l).width + 0.5em }; let ligne(x) = [#h(-n)#devant#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }
  #let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }
  #let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }
  #let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }
  // ubumark: fin de l’en-tête
  #block(sticky: true, above: 0pt, below: 0pt)
  #v(0pt, weak: true)
  #context block(width: 100%, sticky: ubu-colle())[
  L'idée : à chaque génération, le nombre d'ancêtres double. En remontant assez loin, on trouve plus d'ancêtres que d'habitants sur la Terre. C'est donc que la même personne est comptée plusieurs fois.
  ]
  
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 1), "1)"),))[Chaque ancêtre a $2$ parents : d'une génération à la précédente, le nombre d'ancêtres double. *On trouve *#{ show math.equation: set text(weight: "bold"); math.bold($u( 2 ) = 4$) };*, *#{ show math.equation: set text(weight: "bold"); math.bold($u( 3 ) = 8$) };* et *#{ show math.equation: set text(weight: "bold"); math.bold($u( 4 ) = 16$) };*.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [On passe d'un terme au suivant en multipliant toujours par $2$. *La suite *#{ show math.equation: set text(weight: "bold"); math.bold($u$) };* est géométrique, de raison *#{ show math.equation: set text(weight: "bold"); math.bold($2$) };*.* Son premier terme est $u( 1 ) = 2$. Pour aller du rang $1$ au rang $n$, on multiplie $n - 1$ fois par $2$ :])[#align(center)[#ubu-calcul[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$u(n)$], [$=$], [$2 times 2^(n-1)$], [],
    [], [$=$], [$2^n$], []
  )]]]
  #ubu-item(numbering("a)", 3), w: "a)")[$u(10)=2^(10)=1 thin 024$, et $10 times 25=250$. *Il y a environ *#{ show math.equation: set text(weight: "bold"); math.bold($250$) };* ans, cela fait *#{ show math.equation: set text(weight: "bold"); math.bold($1 thin 024$) };* ancêtres.*]]
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 2), "1)"),))[$1 thin 000 div 25=40$. *Il y a *#{ show math.equation: set text(weight: "bold"); math.bold($40$) };* générations en *#{ show math.equation: set text(weight: "bold"); math.bold($1 thin 000$) };* ans.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [On cherche $u(40)=2^(40)$. On regroupe les facteurs par dix :])[#align(center)[#ubu-calcul[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$2^(40)$], [$=$], [$(2^(10))^4$], [],
    [], [], [$approx (10^3)^4$], [],
    [], [], [$approx 10^(12)$], []
  )]]
  
  *La formule donne environ *#{ show math.equation: set text(weight: "bold"); math.bold($10^(12)$) };* ancêtres, c'est-à-dire mille milliards.* La calculatrice affiche $2^(40) approx 1","1 times 10^(12)$.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 3), w: "a)", tete: [$300$ millions s'écrit $3 times 10^8$. On divise :])[$ frac(1","1 times 10^(12), 3 times 10^8) approx 3 thin 700 $
  
  *On trouve plus de *#{ show math.equation: set text(weight: "bold"); math.bold($3 thin 000$) };* fois plus d'ancêtres que d'habitants sur la Terre. C'est impossible !*]]
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 3), "1)"),))[La suite $u$ est croissante, car ses termes sont strictement positifs et sa raison $2$ est plus grande que $1$. À la calculatrice, $u(28)=268 thin 435 thin 456$ et $u(29)=536 thin 870 thin 912$. Donc $u(28)<300 thin 000 thin 000$ et $u(29)>300 thin 000 thin 000$. *La première génération qui dépasse *#{ show math.equation: set text(weight: "bold"); math.bold($300$) };* millions est la génération *#{ show math.equation: set text(weight: "bold"); math.bold($29$) };*.*]
  #ubu-item(numbering("a)", 2), w: "a)")[$29 times 25=725$. *Cela correspond à *#{ show math.equation: set text(weight: "bold"); math.bold($725$) };* ans avant nous.*]
  #ubu-item(numbering("a)", 3), w: "a)")[$1 thin 000 div 30 approx 33","3$ : il y a $33$ générations complètes. À la calculatrice, $2^(33) approx 8","6 times 10^9$, soit plus de $8$ milliards d'ancêtres. C'est encore près de $30$ fois la population de la Terre à cette époque. *Le problème ne disparaît pas : changer la durée d'une génération ne règle rien.*]]
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 4), "1)"),))[*On compte *#{ show math.equation: set text(weight: "bold"); math.bold($2$) };* parents, *#{ show math.equation: set text(weight: "bold"); math.bold($4$) };* grands-parents, mais seulement *#{ show math.equation: set text(weight: "bold"); math.bold($6$) };* arrière-grands-parents.* Les deux premiers nombres sont bien $u( 1 )$ et $u( 2 )$. Mais $u( 3 ) = 8$ : il manque $2$ personnes.
  
  L'arbre a bien $8$ places pour les arrière-grands-parents. Mais les deux personnes en orange occupent chacune $2$ places, une du côté de chaque parent.]
  #ubu-item(numbering("a)", 2), w: "a)")[Chacune de ces $6$ personnes a $2$ parents, et $6 times 2=12$. *À la génération *#{ show math.equation: set text(weight: "bold"); math.bold($4$) };*, il y a *#{ show math.equation: set text(weight: "bold"); math.bold($12$) };* ancêtres différents, au lieu de *#{ show math.equation: set text(weight: "bold"); math.bold($u( 4 ) = 16$) };*.*]
  #ubu-item(numbering("a)", 3), w: "a)")[*La formule compte les places dans l'arbre, et non les personnes.* Elle suppose que tous les ancêtres sont différents.
  
  Il y a mille ans, l'arbre a environ mille milliards de places, pour quelques centaines de millions d'habitants. Une même personne occupe donc un très grand nombre de places. Et si l'on prend deux personnes au hasard, elles ont des ancêtres communs : nous sommes tous un peu cousins.]]
]
]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[6]],
    [#text(weight: "bold")[Combien d'ancêtres il y a mille ans ? \[autonomous\]]],
    []
  )
]
#[
// <polices-du-corrige>
#set text(font: "Shantell Sans", weight: "light")
#show math.equation: set text(font: "Chiphre Math")
// </polices-du-corrige>
#block(width: 100%, fill: rgb("#f0f0f0"), inset: 10pt, radius: 4pt, above: 0.5em)[
  #show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")
  #let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }
  #let ubu-calcul(it) = context { let m = query(selector(<ubu-coupure>).before(here())); let t = if m.len() == 0 { measure(it) } else { measure(width: m.last().value, it) }; let h = if page.flipped { page.width } else { page.height }; block(breakable: type(h) == length and t.height > 0.55 * h, it) }
  #let ubu-item(num, body, w: "a)", tete: none, avant: ()) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let d = 0.5em; let devant = []; for (m, l) in avant.rev() { let r = d + measure(m).width; devant = [#h(-r)#m#h(d)] + devant; d += measure(l).width + 0.5em }; let ligne(x) = [#h(-n)#devant#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }
  #let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }
  #let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }
  #let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }
  // ubumark: fin de l’en-tête
  #block(sticky: true, above: 0pt, below: 0pt)
  #v(0pt, weak: true)
  #context block(width: 100%, sticky: ubu-colle())[
  L'idée : à chaque génération, le nombre d'ancêtres double. En remontant assez loin, on trouve plus d'ancêtres que d'habitants sur la Terre. C'est donc que la même personne est comptée plusieurs fois.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)", tete: [Chaque ancêtre a $2$ parents : on passe d'un terme au suivant en multipliant toujours par $2$. *La suite *#{ show math.equation: set text(weight: "bold"); math.bold($u$) };* est géométrique, de raison *#{ show math.equation: set text(weight: "bold"); math.bold($2$) };*.* Son premier terme est $u( 1 ) = 2$. Pour aller du rang $1$ au rang $n$, on multiplie $n - 1$ fois par $2$ :])[#align(center)[#ubu-calcul[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$u(n)$], [$=$], [$2 times 2^(n-1)$], [],
    [], [$=$], [$2^n$], []
  )]]
  
  *Donc *#{ show math.equation: set text(weight: "bold"); math.bold($u(n)=2^n$) };*.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 2), "1)"),), tete: [$1 thin 000 div 25=40$ : il y a $40$ générations en $1 thin 000$ ans. À la calculatrice, $u(40)=2^(40) approx 1","1 times 10^(12)$. *La formule donne plus de mille milliards d'ancêtres.* On compare avec $300$ millions, c'est-à-dire $3 times 10^8$ :])[$ frac(1","1 times 10^(12), 3 times 10^8) approx 3 thin 700 $
  
  *C'est plus de *#{ show math.equation: set text(weight: "bold"); math.bold($3 thin 000$) };* fois la population de la Terre. C'est impossible !*]
  #ubu-item(numbering("a)", 2), w: "a)")[La suite $u$ est croissante, car ses termes sont strictement positifs et sa raison $2$ est plus grande que $1$. À la calculatrice, $u(28)=268 thin 435 thin 456$ et $u(29)=536 thin 870 thin 912$. Donc $u(28)<300 thin 000 thin 000$ et $u(29)>300 thin 000 thin 000$. *La première génération qui dépasse *#{ show math.equation: set text(weight: "bold"); math.bold($300$) };* millions est la génération *#{ show math.equation: set text(weight: "bold"); math.bold($29$) };*.* Comme $29 times 25=725$, *cela correspond à *#{ show math.equation: set text(weight: "bold"); math.bold($725$) };* ans avant nous*.]]
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 3), "1)"),))[*On compte *#{ show math.equation: set text(weight: "bold"); math.bold($6$) };* arrière-grands-parents différents, au lieu de *#{ show math.equation: set text(weight: "bold"); math.bold($u( 3 ) = 8$) };*.* L'arbre a bien $8$ places. Mais les deux personnes en orange occupent chacune $2$ places, une du côté de chaque parent.]
  #ubu-item(numbering("a)", 2), w: "a)")[Chacune de ces $6$ personnes a $2$ parents, et $6 times 2=12$. *À la génération *#{ show math.equation: set text(weight: "bold"); math.bold($4$) };*, il y a *#{ show math.equation: set text(weight: "bold"); math.bold($12$) };* ancêtres différents, au lieu de *#{ show math.equation: set text(weight: "bold"); math.bold($u( 4 ) = 16$) };*.*]]
  #ubu-item(numbering("1)", 4), w: "1)")[*La formule compte les places dans l'arbre, et non les personnes.* Elle suppose que tous les ancêtres sont différents.
  
  Il y a mille ans, l'arbre a environ mille milliards de places, pour quelques centaines de millions d'habitants. Une même personne occupe donc un très grand nombre de places. Et si l'on prend deux personnes au hasard, elles ont des ancêtres communs : nous sommes tous un peu cousins.]
]
]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, sticky: true, above: 3.5em, below: 1em)[
  #text(fill: rgb("#fc8f1b"), weight: "bold", size: 1.15em)[#smallcaps[Quand la croissance s'emballe]]
  #v(-0.6em)
  #line(length: 100%, stroke: 1.2pt + rgb("#fc8f1b"))
]

#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[7]],
    [#text(weight: "bold")[La pyramide de Ponzi \[guided\]]],
    []
  )
]
#[
// <polices-du-corrige>
#set text(font: "Shantell Sans", weight: "light")
#show math.equation: set text(font: "Chiphre Math")
// </polices-du-corrige>
#block(width: 100%, fill: rgb("#f0f0f0"), inset: 10pt, radius: 4pt, above: 0.5em)[
  #show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")
  #let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }
  #let ubu-calcul(it) = context { let m = query(selector(<ubu-coupure>).before(here())); let t = if m.len() == 0 { measure(it) } else { measure(width: m.last().value, it) }; let h = if page.flipped { page.width } else { page.height }; block(breakable: type(h) == length and t.height > 0.55 * h, it) }
  #let ubu-item(num, body, w: "a)", tete: none, avant: ()) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let d = 0.5em; let devant = []; for (m, l) in avant.rev() { let r = d + measure(m).width; devant = [#h(-r)#m#h(d)] + devant; d += measure(l).width + 0.5em }; let ligne(x) = [#h(-n)#devant#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }
  #let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }
  #let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }
  #let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }
  // ubumark: fin de l’en-tête
  #block(sticky: true, above: 0pt, below: 0pt)
  #v(0pt, weak: true)
  #context block(width: 100%, sticky: ubu-colle())[
  L'idée : pour tenir sa promesse, l'escroc a besoin chaque mois de plus de nouveaux clients que le mois précédent. Ce nombre augmente de façon exponentielle, alors que la population, elle, est limitée.
  ]
  
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 1), "1)"),))[$160 times 1 thin 000=160 thin 000$ et $160 times 1 thin 500=240 thin 000$. *L'escroc reçoit *#{ show math.equation: set text(weight: "bold"); math.bold($160 thin 000$) };* € et doit rendre *#{ show math.equation: set text(weight: "bold"); math.bold($240 thin 000$) };* € un mois plus tard.*]
  #ubu-item(numbering("a)", 2), w: "a)")[Chaque nouveau client apporte $1 thin 000$ €, et $240 thin 000 div 1 thin 000=240$. *Il lui faut *#{ show math.equation: set text(weight: "bold"); math.bold($240$) };* nouveaux clients au mois *#{ show math.equation: set text(weight: "bold"); math.bold($1$) };* : *#{ show math.equation: set text(weight: "bold"); math.bold($p( 1 ) = 240$) };*.*]
  #ubu-item(numbering("a)", 3), w: "a)")[Au mois $2$, il doit payer $240$ clients : $240 times 1 thin 500=360 thin 000$. Il lui faut $360$ nouveaux clients. Au mois $3$, il doit payer ces $360$ clients : $360 times 1 thin 500=540 thin 000$. *Donc *#{ show math.equation: set text(weight: "bold"); math.bold($p( 2 ) = 360$) };* et *#{ show math.equation: set text(weight: "bold"); math.bold($p( 3 ) = 540$) };*.*]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 2), "1)"),), tete: [Au mois $n + 1$, l'escroc reçoit $1 thin 000$ € de chacun des $p( n + 1 )$ nouveaux clients. Avec cet argent, il paie exactement $1 thin 500$ € à chacun des $p( n )$ clients du mois $n$. *Donc *#{ show math.equation: set text(weight: "bold"); math.bold($1 thin 000 times p(n+1)=1 thin 500 times p(n)$) };*.* On divise par $1 thin 000$ :])[$ p(n+1)=1","5 times p(n) $
  
  On passe d'un terme au suivant en multipliant toujours par $1","5$. *La suite *#{ show math.equation: set text(weight: "bold"); math.bold($p$) };* est géométrique, de raison *#{ show math.equation: set text(weight: "bold"); math.bold($1","5$) };*.* Multiplier par $1","5$, c'est augmenter de $50$ % : c'est le gain promis.]
  #ubu-item(numbering("a)", 2), w: "a)")[Le premier terme est $p( 0 ) = 160$. *Donc *#{ show math.equation: set text(weight: "bold"); math.bold($p(n)=160 times 1","5^n$) };*.*]
  #ubu-item(numbering("a)", 3), w: "a)")[À la calculatrice, $p(12)=160 times 1","5^(12) approx 20 thin 759$. *Il faut environ *#{ show math.equation: set text(weight: "bold"); math.bold($20 thin 759$) };* nouveaux clients pour le seul mois *#{ show math.equation: set text(weight: "bold"); math.bold($12$) };*.* Le modèle ne donne pas toujours un nombre entier : on arrondit.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 3), w: "1)", tete: [La suite $p$ est croissante, car ses termes sont strictement positifs et sa raison $1","5$ est plus grande que $1$.])[#ubu-item(numbering("a)", 1), w: "a)")[À la calculatrice, $p(15) approx 70 thin 063$ et $p(16) approx 105 thin 095$. Donc $p(15)<100 thin 000$ et $p(16)>100 thin 000$. *C'est au mois *#{ show math.equation: set text(weight: "bold"); math.bold($16$) };*.*]
  #ubu-item(numbering("a)", 2), w: "a)")[$8$ milliards s'écrit $8 times 10^9$. À la calculatrice, $p(43) approx 5","97 times 10^9$ et $p(44) approx 8","96 times 10^9$. Donc $p(43)<8 times 10^9$ et $p(44)>8 times 10^9$. *C'est au mois *#{ show math.equation: set text(weight: "bold"); math.bold($44$) };*, moins de *#{ show math.equation: set text(weight: "bold"); math.bold($4$) };* ans après le début.*]
  #ubu-item(numbering("a)", 3), w: "a)")[*Non, ce n'est pas une malchance.* Au plus tard au mois $44$, il faudrait plus de nouveaux clients qu'il n'y a d'habitants sur la Terre. *L'effondrement est certain dès le premier jour.* On ne sait pas quand il arrivera, mais il arrivera.]]
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 4), "1)"),))[Les clients du mois $5$ devaient être payés au mois $6$. Personne ne vient, donc ils ne sont jamais payés. Or $p( 4 ) = 1","5 times 540 = 810$ et $p( 5 ) = 1","5 times 810 = 1215$. Chacun perd les $1 thin 000$ € qu'il a versés, et $1 thin 215 times 1 thin 000=1 thin 215 thin 000$. *Les *#{ show math.equation: set text(weight: "bold"); math.bold($1 thin 215$) };* clients du mois *#{ show math.equation: set text(weight: "bold"); math.bold($5$) };* perdent en tout *#{ show math.equation: set text(weight: "bold"); math.bold($1 thin 215 thin 000$) };* €.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [Les clients des mois $0$ à $4$ ont été payés :])[$ 160+240+360+540+810=2 thin 110 $
  
  Chacun a versé $1 thin 000$ € et reçu $1 thin 500$ € : il gagne $500$ €. Or $2 thin 110 times 500=1 thin 055 thin 000$. *Les *#{ show math.equation: set text(weight: "bold"); math.bold($2 thin 110$) };* clients payés ont gagné en tout *#{ show math.equation: set text(weight: "bold"); math.bold($1 thin 055 thin 000$) };* €.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 3), w: "a)", tete: [$1 thin 215 thin 000-1 thin 055 thin 000=160 thin 000$. Les perdants ont perdu $160 thin 000$ € de plus que ce que les autres ont gagné.])[#table(
    columns: 4,
    align: (left, left, left, left),
    table.header([*Personnes*], [*Nombre*], [*Pour chacun (€)*], [*Total (€)*]),
    [Clients des mois $0$ à $4$], [$2 thin 110$], [$+500$], [$+1 thin 055 thin 000$],
    [Clients du mois $5$], [$1 thin 215$], [$-1 thin 000$], [$-1 thin 215 thin 000$],
    [Escroc], [$1$], [$+160 thin 000$], [$+160 thin 000$]
  )
  
  *La différence est dans la poche de l'escroc : c'est l'argent versé au mois *#{ show math.equation: set text(weight: "bold"); math.bold($0$) };*.* La somme des trois totaux est $0$. Aucune richesse n'a été créée : tout ce que les uns gagnent, d'autres le perdent.]]
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 5), "1)"),))[Chaque client verse $1 thin 000$ € et reçoit $10$ % de plus. Augmenter de $10$ %, c'est multiplier par $1","1$ : il reçoit $1 thin 100$ €. Le même raisonnement qu'à la question 2) donne $1 thin 000 times q(n+1)=1 thin 100 times q(n)$, donc $q(n+1)=1","1 times q(n)$. On passe d'un terme au suivant en multipliant toujours par $1","1$ : la suite $q$ est géométrique, de raison $1","1$. Son premier terme est $q( 0 ) = 160$. *Donc *#{ show math.equation: set text(weight: "bold"); math.bold($q(n)=160 times 1","1^n$) };*.*]
  #ubu-item(numbering("a)", 2), w: "a)")[La suite $q$ est croissante, car sa raison $1","1$ est plus grande que $1$. À la calculatrice, $q(67) approx 94 thin 936$ et $q(68) approx 104 thin 429$. Donc $q(67)<100 thin 000$ et $q(68)>100 thin 000$. *C'est au mois *#{ show math.equation: set text(weight: "bold"); math.bold($68$) };*.*]
  #ubu-item(numbering("a)", 3), w: "a)")[*Ce qui change : l'effondrement peut arriver plus tard.* Le système a besoin de $100 thin 000$ nouveaux clients au mois $68$, au lieu du mois $16$. *Ce qui ne change pas : l'effondrement est certain.* Dès que la raison est plus grande que $1$, le nombre de clients nécessaire finit par dépasser n'importe quelle population.]]
]
]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[8]],
    [#text(weight: "bold")[La pyramide de Ponzi \[autonomous\]]],
    []
  )
]
#[
// <polices-du-corrige>
#set text(font: "Shantell Sans", weight: "light")
#show math.equation: set text(font: "Chiphre Math")
// </polices-du-corrige>
#block(width: 100%, fill: rgb("#f0f0f0"), inset: 10pt, radius: 4pt, above: 0.5em)[
  #show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")
  #let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }
  #let ubu-calcul(it) = context { let m = query(selector(<ubu-coupure>).before(here())); let t = if m.len() == 0 { measure(it) } else { measure(width: m.last().value, it) }; let h = if page.flipped { page.width } else { page.height }; block(breakable: type(h) == length and t.height > 0.55 * h, it) }
  #let ubu-item(num, body, w: "a)", tete: none, avant: ()) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let d = 0.5em; let devant = []; for (m, l) in avant.rev() { let r = d + measure(m).width; devant = [#h(-r)#m#h(d)] + devant; d += measure(l).width + 0.5em }; let ligne(x) = [#h(-n)#devant#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }
  #let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }
  #let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }
  #let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }
  // ubumark: fin de l’en-tête
  #block(sticky: true, above: 0pt, below: 0pt)
  #v(0pt, weak: true)
  #context block(width: 100%, sticky: ubu-colle())[
  L'idée : pour tenir sa promesse, l'escroc a besoin chaque mois de plus de nouveaux clients que le mois précédent. Ce nombre augmente de façon exponentielle, alors que la population, elle, est limitée.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)", tete: [Au mois $n + 1$, l'escroc reçoit $1 thin 000$ € de chacun des $p( n + 1 )$ nouveaux clients. Avec cet argent, il paie exactement $1 thin 500$ € à chacun des $p( n )$ clients du mois $n$. Donc $1 thin 000 times p(n+1)=1 thin 500 times p(n)$. On divise par $1 thin 000$ :])[$ p(n+1)=1","5 times p(n) $
  
  On passe d'un terme au suivant en multipliant toujours par $1","5$. *La suite *#{ show math.equation: set text(weight: "bold"); math.bold($p$) };* est géométrique, de raison *#{ show math.equation: set text(weight: "bold"); math.bold($1","5$) };*.* Son premier terme est $p( 0 ) = 160$. *Donc *#{ show math.equation: set text(weight: "bold"); math.bold($p(n)=160 times 1","5^n$) };*.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 2), w: "1)", tete: [La suite $p$ est croissante, car ses termes sont strictement positifs et sa raison $1","5$ est plus grande que $1$. Le modèle ne donne pas toujours un nombre entier : on arrondit.])[#ubu-item(numbering("a)", 1), w: "a)")[À la calculatrice, $p(15) approx 70 thin 063$ et $p(16) approx 105 thin 095$. Donc $p(15)<100 thin 000$ et $p(16)>100 thin 000$. *C'est au mois *#{ show math.equation: set text(weight: "bold"); math.bold($16$) };*.*]
  #ubu-item(numbering("a)", 2), w: "a)")[$8$ milliards s'écrit $8 times 10^9$. À la calculatrice, $p(43) approx 5","97 times 10^9$ et $p(44) approx 8","96 times 10^9$. Donc $p(43)<8 times 10^9$ et $p(44)>8 times 10^9$. *C'est au mois *#{ show math.equation: set text(weight: "bold"); math.bold($44$) };*, moins de *#{ show math.equation: set text(weight: "bold"); math.bold($4$) };* ans après le début.*
  
  À ce moment-là, il faudrait plus de nouveaux clients qu'il n'y a d'habitants sur la Terre. *Le système s'effondre donc forcément. Ce n'est pas une malchance : c'est certain dès le premier jour.*]]
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 3), "1)"),))[Les clients du mois $5$ devaient être payés au mois $6$ : ils ne le sont jamais. Les nombres de clients des mois $0$ à $5$ sont $160$, $240$, $360$, $540$, $810$ et $1 thin 215$. Chaque client du mois $5$ perd les $1 thin 000$ € qu'il a versés, et $1 thin 215 times 1 thin 000=1 thin 215 thin 000$. #{ show math.equation: set text(weight: "bold"); math.bold($1 thin 215$) };* clients perdent leur argent, en tout *#{ show math.equation: set text(weight: "bold"); math.bold($1 thin 215 thin 000$) };* €.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [Les clients des mois $0$ à $4$ ont été payés :])[$ 160+240+360+540+810=2 thin 110 $
  
  Chacun gagne $500$ €, et $2 thin 110 times 500=1 thin 055 thin 000$. *Les autres clients ont gagné en tout *#{ show math.equation: set text(weight: "bold"); math.bold($1 thin 055 thin 000$) };* €.*
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Or $1 thin 215 thin 000-1 thin 055 thin 000=160 thin 000$. *La différence, *#{ show math.equation: set text(weight: "bold"); math.bold($160 thin 000$) };* €, est dans la poche de l'escroc : c'est l'argent versé au mois *#{ show math.equation: set text(weight: "bold"); math.bold($0$) };*.*
  ]
  
  #table(
    columns: 4,
    align: (left, left, left, left),
    table.header([*Personnes*], [*Nombre*], [*Pour chacun (€)*], [*Total (€)*]),
    [Clients des mois $0$ à $4$], [$2 thin 110$], [$+500$], [$+1 thin 055 thin 000$],
    [Clients du mois $5$], [$1 thin 215$], [$-1 thin 000$], [$-1 thin 215 thin 000$],
    [Escroc], [$1$], [$+160 thin 000$], [$+160 thin 000$]
  )
  
  La somme des trois totaux est $0$. Aucune richesse n'a été créée : tout ce que les uns gagnent, d'autres le perdent.]]
  #ubu-item(numbering("1)", 4), w: "1)")[Augmenter de $10$ %, c'est multiplier par $1","1$ : chaque client reçoit $1 thin 100$ €. Le même raisonnement qu'à la question 1) donne $1 thin 000 times q(n+1)=1 thin 100 times q(n)$, donc $q(n+1)=1","1 times q(n)$. La suite $q$ est géométrique, de raison $1","1$, et $q( 0 ) = 160$. *Donc *#{ show math.equation: set text(weight: "bold"); math.bold($q(n)=160 times 1","1^n$) };*.*
  
  La suite $q$ est croissante, car sa raison $1","1$ est plus grande que $1$. À la calculatrice, $q(67) approx 94 thin 936$ et $q(68) approx 104 thin 429$. Donc $q(67)<100 thin 000$ et $q(68)>100 thin 000$. *C'est au mois *#{ show math.equation: set text(weight: "bold"); math.bold($68$) };*.*
  
  *Non, ce système n'est pas plus solide : l'effondrement peut arriver plus tard, mais il est certain.* Dès que la raison est plus grande que $1$, le nombre de clients nécessaire finit par dépasser n'importe quelle population.]
]
]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[9]],
    [#text(weight: "bold")[Malthus : la population et les ressources \[guided\]]],
    []
  )
]
#[
// <polices-du-corrige>
#set text(font: "Shantell Sans", weight: "light")
#show math.equation: set text(font: "Chiphre Math")
// </polices-du-corrige>
#block(width: 100%, fill: rgb("#f0f0f0"), inset: 10pt, radius: 4pt, above: 0.5em)[
  #show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")
  #let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }
  #let ubu-calcul(it) = context { let m = query(selector(<ubu-coupure>).before(here())); let t = if m.len() == 0 { measure(it) } else { measure(width: m.last().value, it) }; let h = if page.flipped { page.width } else { page.height }; block(breakable: type(h) == length and t.height > 0.55 * h, it) }
  #let ubu-item(num, body, w: "a)", tete: none, avant: ()) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let d = 0.5em; let devant = []; for (m, l) in avant.rev() { let r = d + measure(m).width; devant = [#h(-r)#m#h(d)] + devant; d += measure(l).width + 0.5em }; let ligne(x) = [#h(-n)#devant#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }
  #let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }
  #let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }
  #let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }
  // ubumark: fin de l’en-tête
  #block(sticky: true, above: 0pt, below: 0pt)
  #v(0pt, weak: true)
  #context block(width: 100%, sticky: ubu-colle())[
  L'idée : la population est multipliée à chaque étape, alors que la nourriture augmente seulement d'une même quantité. Une croissance exponentielle finit toujours par dépasser une croissance linéaire.
  ]
  
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 1), "1)"),), tete: [Pour $p$, on multiplie chaque fois par $2$. Pour $r$, on ajoute chaque fois $1$.])[#table(
    columns: 6,
    align: (left, left, left, left, left, left),
    table.header([*$n$*], [*$0$*], [*$1$*], [*$2$*], [*$3$*], [*$4$*]),
    [$p(n)$], [$1$], [$2$], [$4$], [$8$], [$16$],
    [$r(n)$], [$1$], [$2$], [$3$], [$4$], [$5$]
  )]
  #ubu-item(numbering("a)", 2), w: "a)")[Pour $p$, on passe d'un terme au suivant en multipliant toujours par $2$. *La suite *#{ show math.equation: set text(weight: "bold"); math.bold($p$) };* est géométrique, de raison *#{ show math.equation: set text(weight: "bold"); math.bold($2$) };*.* Son premier terme est $p( 0 ) = 1$, donc #{ show math.equation: set text(weight: "bold"); math.bold($p(n)=2^n$) };.
  
  Pour $r$, on passe d'un terme au suivant en ajoutant toujours $1$. *La suite *#{ show math.equation: set text(weight: "bold"); math.bold($r$) };* est arithmétique, de raison *#{ show math.equation: set text(weight: "bold"); math.bold($1$) };*.* Son premier terme est $r( 0 ) = 1$, donc #{ show math.equation: set text(weight: "bold"); math.bold($r( n ) = 1 + n$) };.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 3), w: "a)", tete: [On calcule aussi $p( 5 ) = 32$ et $r( 5 ) = 6$.])[#import "@preview/cetz:0.3.0"
  
  #align(center, cetz.canvas({
    import cetz.draw: *
    // grille
    line((0, 0), (0, 4.875), stroke: 0.3pt + luma(205))
    line((1.083, 0), (1.083, 4.875), stroke: 0.3pt + luma(205))
    line((2.167, 0), (2.167, 4.875), stroke: 0.3pt + luma(205))
    line((3.25, 0), (3.25, 4.875), stroke: 0.3pt + luma(205))
    line((4.333, 0), (4.333, 4.875), stroke: 0.3pt + luma(205))
    line((5.417, 0), (5.417, 4.875), stroke: 0.3pt + luma(205))
    line((6.5, 0), (6.5, 4.875), stroke: 0.3pt + luma(205))
    line((0, 0), (6.5, 0), stroke: 0.3pt + luma(205))
    line((0, 0.696), (6.5, 0.696), stroke: 0.3pt + luma(205))
    line((0, 1.393), (6.5, 1.393), stroke: 0.3pt + luma(205))
    line((0, 2.089), (6.5, 2.089), stroke: 0.3pt + luma(205))
    line((0, 2.786), (6.5, 2.786), stroke: 0.3pt + luma(205))
    line((0, 3.482), (6.5, 3.482), stroke: 0.3pt + luma(205))
    line((0, 4.179), (6.5, 4.179), stroke: 0.3pt + luma(205))
    line((0, 4.875), (6.5, 4.875), stroke: 0.3pt + luma(205))
    // axes
    line((0, 0), (6.85, 0), stroke: 0.6pt, mark: (end: ">", fill: black))
    line((0, 0), (0, 5.225), stroke: 0.6pt, mark: (end: ">", fill: black))
    // titre axe x
    content((6.5, 0.08), anchor: "south-east", text(size: 7.5pt, "périodes de 25 ans"))
    // titre axe y
    content((0.1, 5.175), anchor: "south-west", text(size: 7.5pt, "population p, nourriture r"))
    // graduations
    line((1.083, -0.06), (1.083, 0.06), stroke: 0.5pt)
    line((2.167, -0.06), (2.167, 0.06), stroke: 0.5pt)
    line((3.25, -0.06), (3.25, 0.06), stroke: 0.5pt)
    line((4.333, -0.06), (4.333, 0.06), stroke: 0.5pt)
    line((5.417, -0.06), (5.417, 0.06), stroke: 0.5pt)
    line((6.5, -0.06), (6.5, 0.06), stroke: 0.5pt)
    line((-0.06, 0.696), (0.06, 0.696), stroke: 0.5pt)
    line((-0.06, 1.393), (0.06, 1.393), stroke: 0.5pt)
    line((-0.06, 2.089), (0.06, 2.089), stroke: 0.5pt)
    line((-0.06, 2.786), (0.06, 2.786), stroke: 0.5pt)
    line((-0.06, 3.482), (0.06, 3.482), stroke: 0.5pt)
    line((-0.06, 4.179), (0.06, 4.179), stroke: 0.5pt)
    line((-0.06, 4.875), (0.06, 4.875), stroke: 0.5pt)
    // nombres
    content((1.083, -0.1), anchor: "north", text(size: 6.5pt, stroke: 2.2pt + white)[1])
    content((1.083, -0.1), anchor: "north", text(size: 6.5pt)[1])
    content((2.167, -0.1), anchor: "north", text(size: 6.5pt, stroke: 2.2pt + white)[2])
    content((2.167, -0.1), anchor: "north", text(size: 6.5pt)[2])
    content((3.25, -0.1), anchor: "north", text(size: 6.5pt, stroke: 2.2pt + white)[3])
    content((3.25, -0.1), anchor: "north", text(size: 6.5pt)[3])
    content((4.333, -0.1), anchor: "north", text(size: 6.5pt, stroke: 2.2pt + white)[4])
    content((4.333, -0.1), anchor: "north", text(size: 6.5pt)[4])
    content((5.417, -0.1), anchor: "north", text(size: 6.5pt, stroke: 2.2pt + white)[5])
    content((5.417, -0.1), anchor: "north", text(size: 6.5pt)[5])
    content((6.5, -0.1), anchor: "north", text(size: 6.5pt, stroke: 2.2pt + white)[6])
    content((6.5, -0.1), anchor: "north", text(size: 6.5pt)[6])
    content((-0.1, 0.696), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[5])
    content((-0.1, 0.696), anchor: "east", text(size: 6.5pt)[5])
    content((-0.1, 1.393), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[10])
    content((-0.1, 1.393), anchor: "east", text(size: 6.5pt)[10])
    content((-0.1, 2.089), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[15])
    content((-0.1, 2.089), anchor: "east", text(size: 6.5pt)[15])
    content((-0.1, 2.786), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[20])
    content((-0.1, 2.786), anchor: "east", text(size: 6.5pt)[20])
    content((-0.1, 3.482), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[25])
    content((-0.1, 3.482), anchor: "east", text(size: 6.5pt)[25])
    content((-0.1, 4.179), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[30])
    content((-0.1, 4.179), anchor: "east", text(size: 6.5pt)[30])
    content((-0.1, 4.875), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[35])
    content((-0.1, 4.875), anchor: "east", text(size: 6.5pt)[35])
    content((-0.1, -0.1), anchor: "north-east", text(size: 6.5pt, stroke: 2.2pt + white)[O])
    content((-0.1, -0.1), anchor: "north-east", text(size: 6.5pt)[O])
    // terme p
    circle((0, 0.139), radius: 0.06, fill: rgb("#2563eb"), stroke: none)
    // terme p
    circle((1.083, 0.279), radius: 0.06, fill: rgb("#2563eb"), stroke: none)
    // terme p
    circle((2.167, 0.557), radius: 0.06, fill: rgb("#2563eb"), stroke: none)
    // terme p
    circle((3.25, 1.114), radius: 0.06, fill: rgb("#2563eb"), stroke: none)
    // terme p
    circle((4.333, 2.229), radius: 0.06, fill: rgb("#2563eb"), stroke: none)
    // terme p
    circle((5.417, 4.457), radius: 0.06, fill: rgb("#2563eb"), stroke: none)
    // terme r
    circle((0, 0.139), radius: 0.06, fill: rgb("#b65a00"), stroke: none)
    // terme r
    circle((1.083, 0.279), radius: 0.06, fill: rgb("#b65a00"), stroke: none)
    // terme r
    circle((2.167, 0.418), radius: 0.06, fill: rgb("#b65a00"), stroke: none)
    // terme r
    circle((3.25, 0.557), radius: 0.06, fill: rgb("#b65a00"), stroke: none)
    // terme r
    circle((4.333, 0.696), radius: 0.06, fill: rgb("#b65a00"), stroke: none)
    // terme r
    circle((5.417, 0.836), radius: 0.06, fill: rgb("#b65a00"), stroke: none)
    // nom
    content((5.537, 4.577), anchor: "south-west", text(size: 9pt, fill: rgb("#2563eb"))[$p$])
    // nom
    content((5.537, 0.956), anchor: "south-west", text(size: 9pt, fill: rgb("#b65a00"))[$r$])
  }))
  
  Les points de $r$ sont alignés. Ceux de $p$ montent de plus en plus vite. *Les deux suites sont égales pour *#{ show math.equation: set text(weight: "bold"); math.bold($n = 0$) };* et *#{ show math.equation: set text(weight: "bold"); math.bold($n = 1$) };*, puis la population s'éloigne très vite de la nourriture.*]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 2), "1)"),), tete: [On divise la nourriture par la population :])[#align(center)[#ubu-calcul[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$display(frac(r(1), p(1)))$], [$=$], [$display(frac(2, 2))=1$], [],
    [$display(frac(r(2), p(2)))$], [$=$], [$display(frac(3, 4))=0","75$], [],
    [$display(frac(r(4), p(4)))$], [$=$], [$display(frac(5, 16))=0","3125$], []
  )]]
  
  *La part de chacun est *#{ show math.equation: set text(weight: "bold"); math.bold($1$) };*, puis *#{ show math.equation: set text(weight: "bold"); math.bold($0","75$) };*, puis *#{ show math.equation: set text(weight: "bold"); math.bold($0","3125$) };*.* Après $4$ périodes, chacun a moins d'un tiers de sa part de départ.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [$200 div 25=8$ : cela fait $8$ périodes. La population vaut $p(8)=2^8=256$ et la nourriture $r( 8 ) = 1 + 8 = 9$. Donc :])[$ frac(r(8), p(8))=frac(9, 256) approx 0","035 $
  
  *Au bout de *#{ show math.equation: set text(weight: "bold"); math.bold($200$) };* ans, chacun n'aurait plus qu'environ *#{ show math.equation: set text(weight: "bold"); math.bold($3","5$) };* % de sa part de départ.*]
  #ubu-item(numbering("a)", 3), w: "a)")[$300 div 25=12$ : cela fait $12$ périodes. $p(12)=2^(12)=4 thin 096$ et $r( 12 ) = 1 + 12 = 13$. *Au bout de *#{ show math.equation: set text(weight: "bold"); math.bold($300$) };* ans, la population serait *#{ show math.equation: set text(weight: "bold"); math.bold($4 thin 096$) };* fois plus grande, et la nourriture seulement *#{ show math.equation: set text(weight: "bold"); math.bold($13$) };* fois.*]]
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 3), "1)"),))[Augmenter de $3$ %, c'est multiplier par $1","03$. On passe d'un terme au suivant en multipliant toujours par $1","03$ : la suite $a$ est géométrique, de raison $1","03$. Son premier terme est $a( 0 ) = 10$. *Donc *#{ show math.equation: set text(weight: "bold"); math.bold($a(n)=10 times 1","03^n$) };*.*
  
  Chaque année, on ajoute $0","6$ : la suite $b$ est arithmétique, de raison $0","6$. Son premier terme est $b( 0 ) = 15$. *Donc *#{ show math.equation: set text(weight: "bold"); math.bold($b( n ) = 15 + 0","6 n$) };*.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [Voici quelques valeurs, arrondies au centième. La dernière ligne donne l'écart $b( n ) - a( n )$.])[#table(
    columns: 6,
    align: (left, left, left, left, left, left),
    table.header([*$n$*], [*$0$*], [*$20$*], [*$40$*], [*$51$*], [*$52$*]),
    [$a(n)$], [$10$], [$18","06$], [$32","62$], [$45","15$], [$46","51$],
    [$b(n)$], [$15$], [$27$], [$39$], [$45","6$], [$46","2$],
    [Écart], [$5$], [$8","94$], [$6","38$], [$0","45$], [$-0","31$]
  )
  
  *L'écart grandit d'abord, puis il se réduit.* Au début, la population gagne moins de $0","6$ million d'habitants par an. Mais $3$ % d'une population de plus en plus grande, c'est de plus en plus. Dès que la population dépasse $20$ millions, elle gagne plus de $0","6$ million par an, et elle rattrape la nourriture.
  
  Au bout de $51$ ans, la nourriture suffit encore : $45","15 < 45","6$. Au bout de $52$ ans, elle ne suffit plus : $46","51 > 46","2$. *La nourriture manque pour la première fois au bout de *#{ show math.equation: set text(weight: "bold"); math.bold($52$) };* ans.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 3), w: "a)", tete: [On peut maintenant nourrir $30 + 0","6 n$ millions de personnes. À la calculatrice :])[#ubu-item([•], w: "•")[pour $n = 65$, la population est $a(65) approx 68","30$ et la nourriture $30 + 0","6 times 65 = 69$ : elle suffit encore ;]
  #ubu-item([•], w: "•")[pour $n = 66$, la population est $a(66) approx 70","35$ et la nourriture $30 + 0","6 times 66 = 69","6$ : elle ne suffit plus.]
  La nourriture manque au bout de $66$ ans, et $66 - 52 = 14$. *Doubler la nourriture de départ ne donne que *#{ show math.equation: set text(weight: "bold"); math.bold($14$) };* ans de répit.*]]
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 4), "1)"),))[De $1800$ à $2025$, il y a $225$ ans, et $225 div 25=9$. Cela fait $9$ doublements : $2^9=512$. *Il y aurait *#{ show math.equation: set text(weight: "bold"); math.bold($512$) };* milliards d'habitants en *#{ show math.equation: set text(weight: "bold"); math.bold($2025$) };*.* C'est $64$ fois plus que les $8$ milliards de $2022$.]
  #ubu-item(numbering("a)", 2), w: "a)")[$8=2^3$ : *la population a doublé *#{ show math.equation: set text(weight: "bold"); math.bold($3$) };* fois*. De $1800$ à $2022$, il y a $222$ ans, et $222 div 3=74$. *Cela fait un doublement tous les *#{ show math.equation: set text(weight: "bold"); math.bold($74$) };* ans environ*, et non tous les $25$ ans.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 3), w: "a)", tete: [Voici deux raisons.])[#ubu-item([•], w: "•")[*La population n'a pas augmenté à taux constant.* Les familles ont moins d'enfants qu'autrefois. Depuis la fin des années 1960, la croissance de la population mondiale ralentit.]
  #ubu-item([•], w: "•")[*La production agricole a augmenté bien plus vite que prévu.*]
  Un modèle vaut ce que valent ses hypothèses. Et aucune croissance à taux constant ne dure toujours.]]
]
]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[10]],
    [#text(weight: "bold")[Malthus : la population et les ressources \[autonomous\]]],
    []
  )
]
#[
// <polices-du-corrige>
#set text(font: "Shantell Sans", weight: "light")
#show math.equation: set text(font: "Chiphre Math")
// </polices-du-corrige>
#block(width: 100%, fill: rgb("#f0f0f0"), inset: 10pt, radius: 4pt, above: 0.5em)[
  #show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")
  #let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }
  #let ubu-calcul(it) = context { let m = query(selector(<ubu-coupure>).before(here())); let t = if m.len() == 0 { measure(it) } else { measure(width: m.last().value, it) }; let h = if page.flipped { page.width } else { page.height }; block(breakable: type(h) == length and t.height > 0.55 * h, it) }
  #let ubu-item(num, body, w: "a)", tete: none, avant: ()) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let d = 0.5em; let devant = []; for (m, l) in avant.rev() { let r = d + measure(m).width; devant = [#h(-r)#m#h(d)] + devant; d += measure(l).width + 0.5em }; let ligne(x) = [#h(-n)#devant#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }
  #let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }
  #let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }
  #let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }
  // ubumark: fin de l’en-tête
  #block(sticky: true, above: 0pt, below: 0pt)
  #v(0pt, weak: true)
  #context block(width: 100%, sticky: ubu-colle())[
  L'idée : la population est multipliée à chaque étape, alors que la nourriture augmente seulement d'une même quantité. Une croissance exponentielle finit toujours par dépasser une croissance linéaire.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)")[Pour $p$, on passe d'un terme au suivant en multipliant toujours par $2$. *La suite *#{ show math.equation: set text(weight: "bold"); math.bold($p$) };* est géométrique, de raison *#{ show math.equation: set text(weight: "bold"); math.bold($2$) };*.* Son premier terme est $p( 0 ) = 1$, donc #{ show math.equation: set text(weight: "bold"); math.bold($p(n)=2^n$) };.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Pour $r$, on passe d'un terme au suivant en ajoutant toujours $1$. *La suite *#{ show math.equation: set text(weight: "bold"); math.bold($r$) };* est arithmétique, de raison *#{ show math.equation: set text(weight: "bold"); math.bold($1$) };*.* Son premier terme est $r( 0 ) = 1$, donc #{ show math.equation: set text(weight: "bold"); math.bold($r( n ) = 1 + n$) };.
  ]
  
  #import "@preview/cetz:0.3.0"
  
  #align(center, cetz.canvas({
    import cetz.draw: *
    // grille
    line((0, 0), (0, 4.875), stroke: 0.3pt + luma(205))
    line((1.083, 0), (1.083, 4.875), stroke: 0.3pt + luma(205))
    line((2.167, 0), (2.167, 4.875), stroke: 0.3pt + luma(205))
    line((3.25, 0), (3.25, 4.875), stroke: 0.3pt + luma(205))
    line((4.333, 0), (4.333, 4.875), stroke: 0.3pt + luma(205))
    line((5.417, 0), (5.417, 4.875), stroke: 0.3pt + luma(205))
    line((6.5, 0), (6.5, 4.875), stroke: 0.3pt + luma(205))
    line((0, 0), (6.5, 0), stroke: 0.3pt + luma(205))
    line((0, 0.696), (6.5, 0.696), stroke: 0.3pt + luma(205))
    line((0, 1.393), (6.5, 1.393), stroke: 0.3pt + luma(205))
    line((0, 2.089), (6.5, 2.089), stroke: 0.3pt + luma(205))
    line((0, 2.786), (6.5, 2.786), stroke: 0.3pt + luma(205))
    line((0, 3.482), (6.5, 3.482), stroke: 0.3pt + luma(205))
    line((0, 4.179), (6.5, 4.179), stroke: 0.3pt + luma(205))
    line((0, 4.875), (6.5, 4.875), stroke: 0.3pt + luma(205))
    // axes
    line((0, 0), (6.85, 0), stroke: 0.6pt, mark: (end: ">", fill: black))
    line((0, 0), (0, 5.225), stroke: 0.6pt, mark: (end: ">", fill: black))
    // titre axe x
    content((6.5, 0.08), anchor: "south-east", text(size: 7.5pt, "périodes de 25 ans"))
    // titre axe y
    content((0.1, 5.175), anchor: "south-west", text(size: 7.5pt, "population p, nourriture r"))
    // graduations
    line((1.083, -0.06), (1.083, 0.06), stroke: 0.5pt)
    line((2.167, -0.06), (2.167, 0.06), stroke: 0.5pt)
    line((3.25, -0.06), (3.25, 0.06), stroke: 0.5pt)
    line((4.333, -0.06), (4.333, 0.06), stroke: 0.5pt)
    line((5.417, -0.06), (5.417, 0.06), stroke: 0.5pt)
    line((6.5, -0.06), (6.5, 0.06), stroke: 0.5pt)
    line((-0.06, 0.696), (0.06, 0.696), stroke: 0.5pt)
    line((-0.06, 1.393), (0.06, 1.393), stroke: 0.5pt)
    line((-0.06, 2.089), (0.06, 2.089), stroke: 0.5pt)
    line((-0.06, 2.786), (0.06, 2.786), stroke: 0.5pt)
    line((-0.06, 3.482), (0.06, 3.482), stroke: 0.5pt)
    line((-0.06, 4.179), (0.06, 4.179), stroke: 0.5pt)
    line((-0.06, 4.875), (0.06, 4.875), stroke: 0.5pt)
    // nombres
    content((1.083, -0.1), anchor: "north", text(size: 6.5pt, stroke: 2.2pt + white)[1])
    content((1.083, -0.1), anchor: "north", text(size: 6.5pt)[1])
    content((2.167, -0.1), anchor: "north", text(size: 6.5pt, stroke: 2.2pt + white)[2])
    content((2.167, -0.1), anchor: "north", text(size: 6.5pt)[2])
    content((3.25, -0.1), anchor: "north", text(size: 6.5pt, stroke: 2.2pt + white)[3])
    content((3.25, -0.1), anchor: "north", text(size: 6.5pt)[3])
    content((4.333, -0.1), anchor: "north", text(size: 6.5pt, stroke: 2.2pt + white)[4])
    content((4.333, -0.1), anchor: "north", text(size: 6.5pt)[4])
    content((5.417, -0.1), anchor: "north", text(size: 6.5pt, stroke: 2.2pt + white)[5])
    content((5.417, -0.1), anchor: "north", text(size: 6.5pt)[5])
    content((6.5, -0.1), anchor: "north", text(size: 6.5pt, stroke: 2.2pt + white)[6])
    content((6.5, -0.1), anchor: "north", text(size: 6.5pt)[6])
    content((-0.1, 0.696), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[5])
    content((-0.1, 0.696), anchor: "east", text(size: 6.5pt)[5])
    content((-0.1, 1.393), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[10])
    content((-0.1, 1.393), anchor: "east", text(size: 6.5pt)[10])
    content((-0.1, 2.089), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[15])
    content((-0.1, 2.089), anchor: "east", text(size: 6.5pt)[15])
    content((-0.1, 2.786), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[20])
    content((-0.1, 2.786), anchor: "east", text(size: 6.5pt)[20])
    content((-0.1, 3.482), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[25])
    content((-0.1, 3.482), anchor: "east", text(size: 6.5pt)[25])
    content((-0.1, 4.179), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[30])
    content((-0.1, 4.179), anchor: "east", text(size: 6.5pt)[30])
    content((-0.1, 4.875), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[35])
    content((-0.1, 4.875), anchor: "east", text(size: 6.5pt)[35])
    content((-0.1, -0.1), anchor: "north-east", text(size: 6.5pt, stroke: 2.2pt + white)[O])
    content((-0.1, -0.1), anchor: "north-east", text(size: 6.5pt)[O])
    // terme p
    circle((0, 0.139), radius: 0.06, fill: rgb("#2563eb"), stroke: none)
    // terme p
    circle((1.083, 0.279), radius: 0.06, fill: rgb("#2563eb"), stroke: none)
    // terme p
    circle((2.167, 0.557), radius: 0.06, fill: rgb("#2563eb"), stroke: none)
    // terme p
    circle((3.25, 1.114), radius: 0.06, fill: rgb("#2563eb"), stroke: none)
    // terme p
    circle((4.333, 2.229), radius: 0.06, fill: rgb("#2563eb"), stroke: none)
    // terme p
    circle((5.417, 4.457), radius: 0.06, fill: rgb("#2563eb"), stroke: none)
    // terme r
    circle((0, 0.139), radius: 0.06, fill: rgb("#b65a00"), stroke: none)
    // terme r
    circle((1.083, 0.279), radius: 0.06, fill: rgb("#b65a00"), stroke: none)
    // terme r
    circle((2.167, 0.418), radius: 0.06, fill: rgb("#b65a00"), stroke: none)
    // terme r
    circle((3.25, 0.557), radius: 0.06, fill: rgb("#b65a00"), stroke: none)
    // terme r
    circle((4.333, 0.696), radius: 0.06, fill: rgb("#b65a00"), stroke: none)
    // terme r
    circle((5.417, 0.836), radius: 0.06, fill: rgb("#b65a00"), stroke: none)
    // nom
    content((5.537, 4.577), anchor: "south-west", text(size: 9pt, fill: rgb("#2563eb"))[$p$])
    // nom
    content((5.537, 0.956), anchor: "south-west", text(size: 9pt, fill: rgb("#b65a00"))[$r$])
  }))]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 2), w: "1)", tete: [$200 div 25=8$ : cela fait $8$ périodes. La population vaut $p(8)=2^8=256$ et la nourriture $r( 8 ) = 1 + 8 = 9$. Donc :])[$ frac(r(8), p(8))=frac(9, 256) approx 0","035 $
  
  *Au bout de *#{ show math.equation: set text(weight: "bold"); math.bold($200$) };* ans, chacun n'aurait plus qu'environ *#{ show math.equation: set text(weight: "bold"); math.bold($3","5$) };* % de sa part de départ.*]
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 3), "1)"),))[Augmenter de $3$ %, c'est multiplier par $1","03$. On passe d'un terme au suivant en multipliant toujours par $1","03$ : la suite $a$ est géométrique, de raison $1","03$. Son premier terme est $a( 0 ) = 10$. *Donc *#{ show math.equation: set text(weight: "bold"); math.bold($a(n)=10 times 1","03^n$) };*.*
  
  Chaque année, on ajoute $0","6$ : la suite $b$ est arithmétique, de raison $0","6$. Son premier terme est $b( 0 ) = 15$. *Donc *#{ show math.equation: set text(weight: "bold"); math.bold($b( n ) = 15 + 0","6 n$) };*.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [Voici quelques valeurs, arrondies au centième. La dernière ligne donne l'écart $b( n ) - a( n )$.])[#table(
    columns: 6,
    align: (left, left, left, left, left, left),
    table.header([*$n$*], [*$0$*], [*$20$*], [*$40$*], [*$51$*], [*$52$*]),
    [$a(n)$], [$10$], [$18","06$], [$32","62$], [$45","15$], [$46","51$],
    [$b(n)$], [$15$], [$27$], [$39$], [$45","6$], [$46","2$],
    [Écart], [$5$], [$8","94$], [$6","38$], [$0","45$], [$-0","31$]
  )
  
  L'écart grandit d'abord, puis il se réduit. En effet, $3$ % d'une population de plus en plus grande, c'est de plus en plus. Dès que la population dépasse $20$ millions, elle gagne plus de $0","6$ million d'habitants par an, et elle rattrape la nourriture.
  
  Au bout de $51$ ans, la nourriture suffit encore : $45","15 < 45","6$. Au bout de $52$ ans, elle ne suffit plus : $46","51 > 46","2$. *La nourriture manque pour la première fois au bout de *#{ show math.equation: set text(weight: "bold"); math.bold($52$) };* ans.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 3), w: "a)", tete: [On peut maintenant nourrir $30 + 0","6 n$ millions de personnes. À la calculatrice :])[#ubu-item([•], w: "•")[pour $n = 65$, la population est $a(65) approx 68","30$ et la nourriture $30 + 0","6 times 65 = 69$ : elle suffit encore ;]
  #ubu-item([•], w: "•")[pour $n = 66$, la population est $a(66) approx 70","35$ et la nourriture $30 + 0","6 times 66 = 69","6$ : elle ne suffit plus.]
  La nourriture manque au bout de $66$ ans, et $66 - 52 = 14$. *Doubler la nourriture de départ ne donne que *#{ show math.equation: set text(weight: "bold"); math.bold($14$) };* ans de répit.*]]
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 4), "1)"),))[De $1800$ à $2025$, il y a $225$ ans, et $225 div 25=9$. Cela fait $9$ doublements : $2^9=512$. *Il y aurait *#{ show math.equation: set text(weight: "bold"); math.bold($512$) };* milliards d'habitants en *#{ show math.equation: set text(weight: "bold"); math.bold($2025$) };*.* C'est $64$ fois plus que les $8$ milliards de $2022$.
  
  En réalité, de $1800$ à $2022$, la population est passée de $1$ à $8$ milliards. Comme $8=2^3$, elle a doublé $3$ fois en $222$ ans. Or $222 div 3=74$ : cela fait un doublement tous les $74$ ans environ.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [Voici deux raisons.])[#ubu-item([•], w: "•")[*La population n'a pas augmenté à taux constant.* Les familles ont moins d'enfants qu'autrefois. Depuis la fin des années 1960, la croissance de la population mondiale ralentit.]
  #ubu-item([•], w: "•")[*La production agricole a augmenté bien plus vite que prévu.*]
  Un modèle vaut ce que valent ses hypothèses. Et aucune croissance à taux constant ne dure toujours.]]
]
]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[11]],
    [#text(weight: "bold")[Le R0 d'une épidémie \[guided\]]],
    []
  )
]
#[
// <polices-du-corrige>
#set text(font: "Shantell Sans", weight: "light")
#show math.equation: set text(font: "Chiphre Math")
// </polices-du-corrige>
#block(width: 100%, fill: rgb("#f0f0f0"), inset: 10pt, radius: 4pt, above: 0.5em)[
  #show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")
  #let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }
  #let ubu-calcul(it) = context { let m = query(selector(<ubu-coupure>).before(here())); let t = if m.len() == 0 { measure(it) } else { measure(width: m.last().value, it) }; let h = if page.flipped { page.width } else { page.height }; block(breakable: type(h) == length and t.height > 0.55 * h, it) }
  #let ubu-item(num, body, w: "a)", tete: none, avant: ()) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let d = 0.5em; let devant = []; for (m, l) in avant.rev() { let r = d + measure(m).width; devant = [#h(-r)#m#h(d)] + devant; d += measure(l).width + 0.5em }; let ligne(x) = [#h(-n)#devant#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }
  #let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }
  #let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }
  #let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }
  // ubumark: fin de l’en-tête
  #block(sticky: true, above: 0pt, below: 0pt)
  #v(0pt, weak: true)
  #context block(width: 100%, sticky: ubu-colle())[
  L'idée : tout dépend du nombre moyen de personnes qu'un malade contamine. S'il est plus grand que $1$, l'épidémie grandit. S'il est plus petit que $1$, elle recule.
  ]
  
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 1), "1)"),))[Chaque malade en contamine $3$ : d'une génération à la suivante, on multiplie par $3$. *On trouve *#{ show math.equation: set text(weight: "bold"); math.bold($c( 1 ) = 30$) };*, *#{ show math.equation: set text(weight: "bold"); math.bold($c( 2 ) = 90$) };* et *#{ show math.equation: set text(weight: "bold"); math.bold($c( 3 ) = 270$) };*.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [On passe d'un terme au suivant en multipliant toujours par $3$. *La suite *#{ show math.equation: set text(weight: "bold"); math.bold($c$) };* est géométrique, de raison *#{ show math.equation: set text(weight: "bold"); math.bold($3$) };*.* Son premier terme est $c( 0 ) = 10$. *Donc *#{ show math.equation: set text(weight: "bold"); math.bold($c(n)=10 times 3^n$) };*.*])[#import "@preview/cetz:0.3.0"
  
  #align(center, cetz.canvas({
    import cetz.draw: *
    // grille
    line((0, 0), (0, 4.875), stroke: 0.3pt + luma(205))
    line((1.3, 0), (1.3, 4.875), stroke: 0.3pt + luma(205))
    line((2.6, 0), (2.6, 4.875), stroke: 0.3pt + luma(205))
    line((3.9, 0), (3.9, 4.875), stroke: 0.3pt + luma(205))
    line((5.2, 0), (5.2, 4.875), stroke: 0.3pt + luma(205))
    line((6.5, 0), (6.5, 4.875), stroke: 0.3pt + luma(205))
    line((0, 0), (6.5, 0), stroke: 0.3pt + luma(205))
    line((0, 0.542), (6.5, 0.542), stroke: 0.3pt + luma(205))
    line((0, 1.083), (6.5, 1.083), stroke: 0.3pt + luma(205))
    line((0, 1.625), (6.5, 1.625), stroke: 0.3pt + luma(205))
    line((0, 2.167), (6.5, 2.167), stroke: 0.3pt + luma(205))
    line((0, 2.708), (6.5, 2.708), stroke: 0.3pt + luma(205))
    line((0, 3.25), (6.5, 3.25), stroke: 0.3pt + luma(205))
    line((0, 3.792), (6.5, 3.792), stroke: 0.3pt + luma(205))
    line((0, 4.333), (6.5, 4.333), stroke: 0.3pt + luma(205))
    line((0, 4.875), (6.5, 4.875), stroke: 0.3pt + luma(205))
    // axes
    line((0, 0), (6.85, 0), stroke: 0.6pt, mark: (end: ">", fill: black))
    line((0, 0), (0, 5.225), stroke: 0.6pt, mark: (end: ">", fill: black))
    // titre axe x
    content((6.5, 0.08), anchor: "south-east", text(size: 7.5pt, "génération"))
    // titre axe y
    content((0.1, 5.175), anchor: "south-west", text(size: 7.5pt, "nouveaux malades"))
    // graduations
    line((1.3, -0.06), (1.3, 0.06), stroke: 0.5pt)
    line((2.6, -0.06), (2.6, 0.06), stroke: 0.5pt)
    line((3.9, -0.06), (3.9, 0.06), stroke: 0.5pt)
    line((5.2, -0.06), (5.2, 0.06), stroke: 0.5pt)
    line((6.5, -0.06), (6.5, 0.06), stroke: 0.5pt)
    line((-0.06, 0.542), (0.06, 0.542), stroke: 0.5pt)
    line((-0.06, 1.083), (0.06, 1.083), stroke: 0.5pt)
    line((-0.06, 1.625), (0.06, 1.625), stroke: 0.5pt)
    line((-0.06, 2.167), (0.06, 2.167), stroke: 0.5pt)
    line((-0.06, 2.708), (0.06, 2.708), stroke: 0.5pt)
    line((-0.06, 3.25), (0.06, 3.25), stroke: 0.5pt)
    line((-0.06, 3.792), (0.06, 3.792), stroke: 0.5pt)
    line((-0.06, 4.333), (0.06, 4.333), stroke: 0.5pt)
    line((-0.06, 4.875), (0.06, 4.875), stroke: 0.5pt)
    // nombres
    content((1.3, -0.1), anchor: "north", text(size: 6.5pt, stroke: 2.2pt + white)[1])
    content((1.3, -0.1), anchor: "north", text(size: 6.5pt)[1])
    content((2.6, -0.1), anchor: "north", text(size: 6.5pt, stroke: 2.2pt + white)[2])
    content((2.6, -0.1), anchor: "north", text(size: 6.5pt)[2])
    content((3.9, -0.1), anchor: "north", text(size: 6.5pt, stroke: 2.2pt + white)[3])
    content((3.9, -0.1), anchor: "north", text(size: 6.5pt)[3])
    content((5.2, -0.1), anchor: "north", text(size: 6.5pt, stroke: 2.2pt + white)[4])
    content((5.2, -0.1), anchor: "north", text(size: 6.5pt)[4])
    content((6.5, -0.1), anchor: "north", text(size: 6.5pt, stroke: 2.2pt + white)[5])
    content((6.5, -0.1), anchor: "north", text(size: 6.5pt)[5])
    content((-0.1, 0.542), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[100])
    content((-0.1, 0.542), anchor: "east", text(size: 6.5pt)[100])
    content((-0.1, 1.083), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[200])
    content((-0.1, 1.083), anchor: "east", text(size: 6.5pt)[200])
    content((-0.1, 1.625), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[300])
    content((-0.1, 1.625), anchor: "east", text(size: 6.5pt)[300])
    content((-0.1, 2.167), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[400])
    content((-0.1, 2.167), anchor: "east", text(size: 6.5pt)[400])
    content((-0.1, 2.708), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[500])
    content((-0.1, 2.708), anchor: "east", text(size: 6.5pt)[500])
    content((-0.1, 3.25), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[600])
    content((-0.1, 3.25), anchor: "east", text(size: 6.5pt)[600])
    content((-0.1, 3.792), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[700])
    content((-0.1, 3.792), anchor: "east", text(size: 6.5pt)[700])
    content((-0.1, 4.333), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[800])
    content((-0.1, 4.333), anchor: "east", text(size: 6.5pt)[800])
    content((-0.1, 4.875), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[900])
    content((-0.1, 4.875), anchor: "east", text(size: 6.5pt)[900])
    content((-0.1, -0.1), anchor: "north-east", text(size: 6.5pt, stroke: 2.2pt + white)[O])
    content((-0.1, -0.1), anchor: "north-east", text(size: 6.5pt)[O])
    // terme c
    circle((0, 0.054), radius: 0.06, fill: rgb("#2563eb"), stroke: none)
    // terme c
    circle((1.3, 0.163), radius: 0.06, fill: rgb("#2563eb"), stroke: none)
    // terme c
    circle((2.6, 0.488), radius: 0.06, fill: rgb("#2563eb"), stroke: none)
    // terme c
    circle((3.9, 1.462), radius: 0.06, fill: rgb("#2563eb"), stroke: none)
    // terme c
    circle((5.2, 4.388), radius: 0.06, fill: rgb("#2563eb"), stroke: none)
  }))
  
  Les points montent de plus en plus vite : c'est une croissance exponentielle.]
  #ubu-item(numbering("a)", 3), w: "a)")[$30 div 5=6$ : c'est la génération $6$. Or $c(6)=10 times 3^6=7 thin 290$. *Au bout de *#{ show math.equation: set text(weight: "bold"); math.bold($30$) };* jours, il y a *#{ show math.equation: set text(weight: "bold"); math.bold($7 thin 290$) };* nouveaux malades.*]]
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 2), "1)"),))[La suite $c$ est croissante, car ses termes sont strictement positifs et sa raison $3$ est plus grande que $1$. À la calculatrice, $c(10)=590 thin 490$ et $c(11)=1 thin 771 thin 470$. Donc $c(10)<1 thin 000 thin 000$ et $c(11)>1 thin 000 thin 000$. *C'est la génération *#{ show math.equation: set text(weight: "bold"); math.bold($11$) };*. Comme *#{ show math.equation: set text(weight: "bold"); math.bold($11 times 5=55$) };*, c'est au bout de *#{ show math.equation: set text(weight: "bold"); math.bold($55$) };* jours.*]
  #ubu-item(numbering("a)", 2), w: "a)")[$c(15)=10 times 3^(15)=143 thin 489 thin 070$. *Cela ferait plus de *#{ show math.equation: set text(weight: "bold"); math.bold($143$) };* millions de nouveaux malades, environ le double de la population de la France.* C'est impossible dans ce pays.]
  #ubu-item(numbering("a)", 3), w: "a)")[Au début, toutes les personnes rencontrées peuvent tomber malades. Ensuite, un malade rencontre de plus en plus de personnes déjà touchées, donc protégées. Il en contamine moins de $3$. Les gens changent aussi leurs habitudes. *Le nombre de malades n'est plus multiplié par *#{ show math.equation: set text(weight: "bold"); math.bold($3$) };* à chaque génération : le modèle n'est bon qu'au début.*]]
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 3), "1)"),))[$10 times 0","8=8$. *Cela veut dire que *#{ show math.equation: set text(weight: "bold"); math.bold($10$) };* malades en contaminent *#{ show math.equation: set text(weight: "bold"); math.bold($8$) };* en moyenne.* Certains n'en contaminent aucun, d'autres un ou plusieurs.]
  #ubu-item(numbering("a)", 2), w: "a)")[On passe d'un terme au suivant en multipliant toujours par $0","8$ : la suite $d$ est géométrique, de raison $0","8$. Son premier terme est $d(0)=1 thin 000$. *Donc *#{ show math.equation: set text(weight: "bold"); math.bold($d(n)=1 thin 000 times 0","8^n$) };*.* Ses termes sont strictement positifs et sa raison est plus petite que $1$ : *la suite *#{ show math.equation: set text(weight: "bold"); math.bold($d$) };* est décroissante, l'épidémie recule*.
  
  Si chaque malade contaminait exactement $1$ personne, la raison serait $1$. *La suite serait constante : il y aurait toujours *#{ show math.equation: set text(weight: "bold"); math.bold($1 thin 000$) };* nouveaux malades.* Le nombre $1$ est la frontière entre une épidémie qui grandit et une épidémie qui recule.]
  #ubu-item(numbering("a)", 3), w: "a)")[À la calculatrice, $d(20) approx 11","5$ et $d(21) approx 9","2$. Donc $d(20)>10$ et $d(21)<10$. La suite $d$ est décroissante. *C'est la génération *#{ show math.equation: set text(weight: "bold"); math.bold($21$) };*. Comme *#{ show math.equation: set text(weight: "bold"); math.bold($21 times 5=105$) };*, c'est au bout de *#{ show math.equation: set text(weight: "bold"); math.bold($105$) };* jours.*]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 4), "1)"),), tete: [$50$ % s'écrit $0","5$ et $70$ % s'écrit $0","7$ :])[#align(center)[#ubu-calcul[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$3 times (1-0","5)$], [$=$], [$1","5$], [],
    [$3 times (1-0","7)$], [$=$], [$0","9$], []
  )]]
  
  *Avec *#{ show math.equation: set text(weight: "bold"); math.bold($50$) };* % de personnes protégées, un malade en contamine *#{ show math.equation: set text(weight: "bold"); math.bold($1","5$) };* en moyenne : l'épidémie continue de grandir. Avec *#{ show math.equation: set text(weight: "bold"); math.bold($70$) };* %, il en contamine *#{ show math.equation: set text(weight: "bold"); math.bold($0","9$) };* : elle recule.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [L'épidémie recule quand ce nombre est plus petit que $1$ :])[#align(center)[#ubu-calcul[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$3(1-x)$], [$<$], [$1$], [],
    [$3-3x$], [$<$], [$1$], [],
    [$2$], [$<$], [$3x$], [],
    [$display(frac(2, 3))$], [$<$], [$x$], []
  )]]
  
  Or $display(frac(2, 3)) approx 0","667$. *L'épidémie recule dès que plus des deux tiers de la population sont protégés.* Deux tiers, c'est un peu moins de $67$ %.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 3), w: "a)", tete: [On remplace $3$ par $15$ :])[#align(center)[#ubu-calcul[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$15(1-x)$], [$<$], [$1$], [],
    [$15-15x$], [$<$], [$1$], [],
    [$14$], [$<$], [$15x$], [],
    [$display(frac(14, 15))$], [$<$], [$x$], []
  )]]
  
  Or $display(frac(14, 15)) approx 0","933$. *Pour la rougeole, il faut plus de *#{ show math.equation: set text(weight: "bold"); math.bold($93","3$) };* % de personnes protégées.*
  
  Plus la maladie est contagieuse, plus il faut de personnes protégées. Celles qui sont protégées protègent aussi celles qui ne peuvent pas l'être : c'est l'immunité collective.]]
]
]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[12]],
    [#text(weight: "bold")[Le R0 d'une épidémie \[autonomous\]]],
    []
  )
]
#[
// <polices-du-corrige>
#set text(font: "Shantell Sans", weight: "light")
#show math.equation: set text(font: "Chiphre Math")
// </polices-du-corrige>
#block(width: 100%, fill: rgb("#f0f0f0"), inset: 10pt, radius: 4pt, above: 0.5em)[
  #show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")
  #let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }
  #let ubu-calcul(it) = context { let m = query(selector(<ubu-coupure>).before(here())); let t = if m.len() == 0 { measure(it) } else { measure(width: m.last().value, it) }; let h = if page.flipped { page.width } else { page.height }; block(breakable: type(h) == length and t.height > 0.55 * h, it) }
  #let ubu-item(num, body, w: "a)", tete: none, avant: ()) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let d = 0.5em; let devant = []; for (m, l) in avant.rev() { let r = d + measure(m).width; devant = [#h(-r)#m#h(d)] + devant; d += measure(l).width + 0.5em }; let ligne(x) = [#h(-n)#devant#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }
  #let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }
  #let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }
  #let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }
  // ubumark: fin de l’en-tête
  #block(sticky: true, above: 0pt, below: 0pt)
  #v(0pt, weak: true)
  #context block(width: 100%, sticky: ubu-colle())[
  L'idée : tout dépend du nombre moyen de personnes qu'un malade contamine. S'il est plus grand que $1$, l'épidémie grandit. S'il est plus petit que $1$, elle recule.
  ]
  
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 1), "1)"),), tete: [On passe d'un terme au suivant en multipliant toujours par $3$. *La suite *#{ show math.equation: set text(weight: "bold"); math.bold($c$) };* est géométrique, de raison *#{ show math.equation: set text(weight: "bold"); math.bold($3$) };*.* Son premier terme est $c( 0 ) = 10$. *Donc *#{ show math.equation: set text(weight: "bold"); math.bold($c(n)=10 times 3^n$) };*.*])[#import "@preview/cetz:0.3.0"
  
  #align(center, cetz.canvas({
    import cetz.draw: *
    // grille
    line((0, 0), (0, 4.875), stroke: 0.3pt + luma(205))
    line((1.3, 0), (1.3, 4.875), stroke: 0.3pt + luma(205))
    line((2.6, 0), (2.6, 4.875), stroke: 0.3pt + luma(205))
    line((3.9, 0), (3.9, 4.875), stroke: 0.3pt + luma(205))
    line((5.2, 0), (5.2, 4.875), stroke: 0.3pt + luma(205))
    line((6.5, 0), (6.5, 4.875), stroke: 0.3pt + luma(205))
    line((0, 0), (6.5, 0), stroke: 0.3pt + luma(205))
    line((0, 0.542), (6.5, 0.542), stroke: 0.3pt + luma(205))
    line((0, 1.083), (6.5, 1.083), stroke: 0.3pt + luma(205))
    line((0, 1.625), (6.5, 1.625), stroke: 0.3pt + luma(205))
    line((0, 2.167), (6.5, 2.167), stroke: 0.3pt + luma(205))
    line((0, 2.708), (6.5, 2.708), stroke: 0.3pt + luma(205))
    line((0, 3.25), (6.5, 3.25), stroke: 0.3pt + luma(205))
    line((0, 3.792), (6.5, 3.792), stroke: 0.3pt + luma(205))
    line((0, 4.333), (6.5, 4.333), stroke: 0.3pt + luma(205))
    line((0, 4.875), (6.5, 4.875), stroke: 0.3pt + luma(205))
    // axes
    line((0, 0), (6.85, 0), stroke: 0.6pt, mark: (end: ">", fill: black))
    line((0, 0), (0, 5.225), stroke: 0.6pt, mark: (end: ">", fill: black))
    // titre axe x
    content((6.5, 0.08), anchor: "south-east", text(size: 7.5pt, "génération"))
    // titre axe y
    content((0.1, 5.175), anchor: "south-west", text(size: 7.5pt, "nouveaux malades"))
    // graduations
    line((1.3, -0.06), (1.3, 0.06), stroke: 0.5pt)
    line((2.6, -0.06), (2.6, 0.06), stroke: 0.5pt)
    line((3.9, -0.06), (3.9, 0.06), stroke: 0.5pt)
    line((5.2, -0.06), (5.2, 0.06), stroke: 0.5pt)
    line((6.5, -0.06), (6.5, 0.06), stroke: 0.5pt)
    line((-0.06, 0.542), (0.06, 0.542), stroke: 0.5pt)
    line((-0.06, 1.083), (0.06, 1.083), stroke: 0.5pt)
    line((-0.06, 1.625), (0.06, 1.625), stroke: 0.5pt)
    line((-0.06, 2.167), (0.06, 2.167), stroke: 0.5pt)
    line((-0.06, 2.708), (0.06, 2.708), stroke: 0.5pt)
    line((-0.06, 3.25), (0.06, 3.25), stroke: 0.5pt)
    line((-0.06, 3.792), (0.06, 3.792), stroke: 0.5pt)
    line((-0.06, 4.333), (0.06, 4.333), stroke: 0.5pt)
    line((-0.06, 4.875), (0.06, 4.875), stroke: 0.5pt)
    // nombres
    content((1.3, -0.1), anchor: "north", text(size: 6.5pt, stroke: 2.2pt + white)[1])
    content((1.3, -0.1), anchor: "north", text(size: 6.5pt)[1])
    content((2.6, -0.1), anchor: "north", text(size: 6.5pt, stroke: 2.2pt + white)[2])
    content((2.6, -0.1), anchor: "north", text(size: 6.5pt)[2])
    content((3.9, -0.1), anchor: "north", text(size: 6.5pt, stroke: 2.2pt + white)[3])
    content((3.9, -0.1), anchor: "north", text(size: 6.5pt)[3])
    content((5.2, -0.1), anchor: "north", text(size: 6.5pt, stroke: 2.2pt + white)[4])
    content((5.2, -0.1), anchor: "north", text(size: 6.5pt)[4])
    content((6.5, -0.1), anchor: "north", text(size: 6.5pt, stroke: 2.2pt + white)[5])
    content((6.5, -0.1), anchor: "north", text(size: 6.5pt)[5])
    content((-0.1, 0.542), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[100])
    content((-0.1, 0.542), anchor: "east", text(size: 6.5pt)[100])
    content((-0.1, 1.083), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[200])
    content((-0.1, 1.083), anchor: "east", text(size: 6.5pt)[200])
    content((-0.1, 1.625), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[300])
    content((-0.1, 1.625), anchor: "east", text(size: 6.5pt)[300])
    content((-0.1, 2.167), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[400])
    content((-0.1, 2.167), anchor: "east", text(size: 6.5pt)[400])
    content((-0.1, 2.708), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[500])
    content((-0.1, 2.708), anchor: "east", text(size: 6.5pt)[500])
    content((-0.1, 3.25), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[600])
    content((-0.1, 3.25), anchor: "east", text(size: 6.5pt)[600])
    content((-0.1, 3.792), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[700])
    content((-0.1, 3.792), anchor: "east", text(size: 6.5pt)[700])
    content((-0.1, 4.333), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[800])
    content((-0.1, 4.333), anchor: "east", text(size: 6.5pt)[800])
    content((-0.1, 4.875), anchor: "east", text(size: 6.5pt, stroke: 2.2pt + white)[900])
    content((-0.1, 4.875), anchor: "east", text(size: 6.5pt)[900])
    content((-0.1, -0.1), anchor: "north-east", text(size: 6.5pt, stroke: 2.2pt + white)[O])
    content((-0.1, -0.1), anchor: "north-east", text(size: 6.5pt)[O])
    // terme c
    circle((0, 0.054), radius: 0.06, fill: rgb("#2563eb"), stroke: none)
    // terme c
    circle((1.3, 0.163), radius: 0.06, fill: rgb("#2563eb"), stroke: none)
    // terme c
    circle((2.6, 0.488), radius: 0.06, fill: rgb("#2563eb"), stroke: none)
    // terme c
    circle((3.9, 1.462), radius: 0.06, fill: rgb("#2563eb"), stroke: none)
    // terme c
    circle((5.2, 4.388), radius: 0.06, fill: rgb("#2563eb"), stroke: none)
  }))]
  #ubu-item(numbering("a)", 2), w: "a)")[$30 div 5=6$ : c'est la génération $6$. Or $c(6)=10 times 3^6=7 thin 290$. *Au bout de *#{ show math.equation: set text(weight: "bold"); math.bold($30$) };* jours, il y a *#{ show math.equation: set text(weight: "bold"); math.bold($7 thin 290$) };* nouveaux malades.*]
  #ubu-item(numbering("a)", 3), w: "a)")[La suite $c$ est croissante, car ses termes sont strictement positifs et sa raison $3$ est plus grande que $1$. À la calculatrice, $c(10)=590 thin 490$ et $c(11)=1 thin 771 thin 470$. Donc $c(10)<1 thin 000 thin 000$ et $c(11)>1 thin 000 thin 000$. *C'est la génération *#{ show math.equation: set text(weight: "bold"); math.bold($11$) };*. Comme *#{ show math.equation: set text(weight: "bold"); math.bold($11 times 5=55$) };*, c'est au bout de *#{ show math.equation: set text(weight: "bold"); math.bold($55$) };* jours.*]]
  #ubu-item(numbering("1)", 2), w: "1)")[$c(15)=10 times 3^(15)=143 thin 489 thin 070$. *Cela ferait plus de *#{ show math.equation: set text(weight: "bold"); math.bold($143$) };* millions de nouveaux malades, environ le double de la population de la France.* C'est impossible dans ce pays.
  
  Au début, toutes les personnes rencontrées peuvent tomber malades. Ensuite, un malade rencontre de plus en plus de personnes déjà touchées, donc protégées. Il en contamine moins de $3$. Les gens changent aussi leurs habitudes. *Le nombre de malades n'est plus multiplié par *#{ show math.equation: set text(weight: "bold"); math.bold($3$) };* à chaque génération : le modèle n'est bon qu'au début.*]
  #ubu-item(numbering("1)", 3), w: "1)")[On passe d'un terme au suivant en multipliant toujours par $0","8$ : la suite $d$ est géométrique, de raison $0","8$. Son premier terme est $d(0)=1 thin 000$. Donc $d(n)=1 thin 000 times 0","8^n$. Ses termes sont strictement positifs et sa raison est plus petite que $1$ : elle est décroissante, l'épidémie recule.
  
  À la calculatrice, $d(20) approx 11","5$ et $d(21) approx 9","2$. Donc $d(20)>10$ et $d(21)<10$. C'est la génération $21$, et $21 times 5=105$. *Il y a moins de *#{ show math.equation: set text(weight: "bold"); math.bold($10$) };* nouveaux malades pour la première fois au bout de *#{ show math.equation: set text(weight: "bold"); math.bold($105$) };* jours.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 4), "1)"),), tete: [On résout :])[#align(center)[#ubu-calcul[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$3(1-x)$], [$<$], [$1$], [],
    [$3-3x$], [$<$], [$1$], [],
    [$2$], [$<$], [$3x$], [],
    [$display(frac(2, 3))$], [$<$], [$x$], []
  )]]
  
  Or $display(frac(2, 3)) approx 0","667$. *L'épidémie recule dès que plus des deux tiers de la population sont protégés.* Deux tiers, c'est un peu moins de $67$ %.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [On remplace $3$ par $15$ :])[#align(center)[#ubu-calcul[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$15(1-x)$], [$<$], [$1$], [],
    [$15-15x$], [$<$], [$1$], [],
    [$14$], [$<$], [$15x$], [],
    [$display(frac(14, 15))$], [$<$], [$x$], []
  )]]
  
  Or $display(frac(14, 15)) approx 0","933$. *Pour la rougeole, il faut plus de *#{ show math.equation: set text(weight: "bold"); math.bold($93","3$) };* % de personnes protégées.*
  
  Plus la maladie est contagieuse, plus il faut de personnes protégées. Celles qui sont protégées protègent aussi celles qui ne peuvent pas l'être : c'est l'immunité collective.]]
]
]



