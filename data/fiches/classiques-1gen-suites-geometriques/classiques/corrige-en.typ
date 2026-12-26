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

#set text(font: "New Computer Modern", size: 10pt, lang: "en")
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
      #align(center)[#text(size: 1.4em, weight: "bold", fill: white)[SOLUTIONS]]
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
  #text(fill: rgb("#fc8f1b"), weight: "bold", size: 1.15em)[#smallcaps[Doubling, again and again]]
  #v(-0.6em)
  #line(length: 100%, stroke: 1.2pt + rgb("#fc8f1b"))
]

#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[1]],
    [#text(weight: "bold")[Folding a sheet of paper to the Moon \[guided\]]],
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
  The idea: with each fold, the thickness doubles. At first, this does not seem much. But repeated doubling very quickly gives huge numbers.
  ]
  
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 1), "1)"),))[With each fold, the thickness is multiplied by $2$. *We find *#{ show math.equation: set text(weight: "bold"); math.bold($u( 1 ) = 0.2$) };*, *#{ show math.equation: set text(weight: "bold"); math.bold($u( 2 ) = 0.4$) };* and *#{ show math.equation: set text(weight: "bold"); math.bold($u( 3 ) = 0.8$) };*.*]
  #ubu-item(numbering("a)", 2), w: "a)")[We go from one term to the next by always multiplying by $2$. *The sequence *#{ show math.equation: set text(weight: "bold"); math.bold($u$) };* is geometric, with common ratio *#{ show math.equation: set text(weight: "bold"); math.bold($2$) };*.* Its terms are strictly positive and its common ratio is greater than $1$: *it is increasing*.]
  #ubu-item(numbering("a)", 3), w: "a)")[The first term is $u( 0 ) = 0.1$. After $n$ folds, we have multiplied by $2$ a total of $n$ times. *So *#{ show math.equation: set text(weight: "bold"); math.bold($u(n)=0.1 times 2^n$) };*.*]]
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 2), "1)"),))[$2^(10)=1 thin 024$. *Ten folds multiply the thickness by about *#{ show math.equation: set text(weight: "bold"); math.bold($1 thin 000$) };*.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [We start from $0.1$ mm and multiply by $1 thin 000$ every ten folds.])[#ubu-item([•], w: "•")[After $10$ folds: about $100$ mm, that is #{ show math.equation: set text(weight: "bold"); math.bold($10$) };* cm*.]
  #ubu-item([•], w: "•")[After $20$ folds: about $100 thin 000$ mm, that is #{ show math.equation: set text(weight: "bold"); math.bold($100$) };* m*.]
  #ubu-item([•], w: "•")[After $30$ folds: about $100 thin 000 thin 000$ mm, that is #{ show math.equation: set text(weight: "bold"); math.bold($100$) };* km*.]]
  #ubu-item(numbering("a)", 3), w: "a)")[$u(20)=0.1 times 2^(20)=104 thin 857.6$. The thickness is $104 thin 857.6$ mm, *or about *#{ show math.equation: set text(weight: "bold"); math.bold($105$) };* m*. The order of magnitude, $100$ m, was right.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 3), w: "1)", tete: [The sequence $u$ is increasing. So we only need to find two consecutive terms, one on each side of the height we want.])[#ubu-item(numbering("a)", 1), w: "a)")[With a calculator, $u(21) approx 209 thin 715$ and $u(22) approx 419 thin 430$. So $u(21)<330 thin 000$ and $u(22)>330 thin 000$. The thickness is about $210$ m after $21$ folds and $419$ m after $22$ folds. *It takes *#{ show math.equation: set text(weight: "bold"); math.bold($22$) };* folds to exceed the Eiffel Tower.*]
  #ubu-item(numbering("a)", 2), w: "a)")[$8 thin 849$ m is equal to $8 thin 849 thin 000$ mm. With a calculator, $u(26) approx 6 thin 710 thin 886$ and $u(27) approx 13 thin 421 thin 773$. So $u(26)<8 thin 849 thin 000$ and $u(27)>8 thin 849 thin 000$. The thickness is about $6 thin 711$ m after $26$ folds and $13 thin 422$ m after $27$ folds. *It takes *#{ show math.equation: set text(weight: "bold"); math.bold($27$) };* folds to exceed Mount Everest.*]
  #ubu-item(numbering("a)", 3), w: "a)")[With a calculator, $u(41) approx 2.199 times 10^(11)$ and $u(42) approx 4.398 times 10^(11)$. So $u(41)<3.844 times 10^(11)$ and $u(42)>3.844 times 10^(11)$. The thickness is about $219 thin 902$ km after $41$ folds and $439 thin 805$ km after $42$ folds. *It takes *#{ show math.equation: set text(weight: "bold"); math.bold($42$) };* folds to go beyond the Moon.*
  
  After $41$ folds, we are only a little more than halfway there. The last fold does all the rest!]]
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 4), "1)"),))[With each fold, the area is divided by $2$: we go from one term to the next by always multiplying by $0.5$. *The sequence *#{ show math.equation: set text(weight: "bold"); math.bold($v$) };* is geometric, with common ratio *#{ show math.equation: set text(weight: "bold"); math.bold($0.5$) };*.* Its terms are strictly positive and its common ratio is less than $1$: *it is decreasing*. Its first term is $v( 0 ) = 623.7$. *So *#{ show math.equation: set text(weight: "bold"); math.bold($v(n)=623.7 times 0.5^n$) };*.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [After $7$ folds:])[#align(center)[#ubu-calcul[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$v(7)$], [$=$], [$623.7 times 0.5^7 approx 4.9$], [],
    [$u(7)$], [$=$], [$0.1 times 2^7=12.8$], []
  )]]
  
  *The area is about *#{ show math.equation: set text(weight: "bold"); math.bold($4.9$) };* cm² and the thickness is *#{ show math.equation: set text(weight: "bold"); math.bold($12.8$) };* mm.*
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  After $10$ folds:
  ]
  
  #align(center)[#ubu-calcul[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$v(10)$], [$=$], [$623.7 times 0.5^(10) approx 0.6$], [],
    [$u(10)$], [$=$], [$0.1 times 2^(10)=102.4$], []
  )]]
  
  *The area is about *#{ show math.equation: set text(weight: "bold"); math.bold($0.6$) };* cm² and the thickness is *#{ show math.equation: set text(weight: "bold"); math.bold($102.4$) };* mm, or about *#{ show math.equation: set text(weight: "bold"); math.bold($10.2$) };* cm.*]
  #ubu-item(numbering("a)", 3), w: "a)")[After $10$ folds, the sheet would be smaller than a square with sides of $1$ cm, and $10$ cm high. *There is nothing left to fold: the sheet is far too small and far too thick.* The calculation is still correct, but it describes an imaginary sheet.
  
  In 2002, the American Britney Gallivan, then a high school student, managed $12$ folds with a very long strip of paper. With paper $0.1$ mm thick, this would give $u(12)=0.1 times 2^(12)=409.6$ mm, or a thickness of about $41$ cm.]]
]
]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[2]],
    [#text(weight: "bold")[Folding a sheet of paper to the Moon \[autonomous\]]],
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
  The idea: with each fold, the thickness doubles. At first, this does not seem much. But repeated doubling very quickly gives huge numbers.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)")[We go from one term to the next by always multiplying by $2$. *The sequence *#{ show math.equation: set text(weight: "bold"); math.bold($u$) };* is geometric, with common ratio *#{ show math.equation: set text(weight: "bold"); math.bold($2$) };*.* Its first term is $u( 0 ) = 0.1$. *So *#{ show math.equation: set text(weight: "bold"); math.bold($u(n)=0.1 times 2^n$) };*.*]
  #ubu-item(numbering("1)", 2), w: "1)")[$2^(10)=1 thin 024$: ten folds multiply the thickness by about $1 thin 000$.
  
  After $10$ folds, the thickness is about $100$ mm, *that is *#{ show math.equation: set text(weight: "bold"); math.bold($10$) };* cm*. After $20$ folds, it is another $1 thin 000$ times greater: about $100 thin 000$ mm, *that is *#{ show math.equation: set text(weight: "bold"); math.bold($100$) };* m*.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 3), w: "1)", tete: [The sequence $u$ is increasing, because its terms are strictly positive and its common ratio $2$ is greater than $1$. So we only need to find two consecutive terms, one on each side of the length we want.])[#ubu-item(numbering("a)", 1), w: "a)")[$8 thin 849$ m is equal to $8 thin 849 thin 000$ mm. With a calculator, $u(26) approx 6 thin 710 thin 886$ and $u(27) approx 13 thin 421 thin 773$. So $u(26)<8 thin 849 thin 000$ and $u(27)>8 thin 849 thin 000$. *It takes *#{ show math.equation: set text(weight: "bold"); math.bold($27$) };* folds to exceed Mount Everest.* The thickness then goes from about $6 thin 711$ m to $13 thin 422$ m.]
  #ubu-item(numbering("a)", 2), w: "a)")[$384 thin 400$ km is equal to $384 thin 400 times 10^6=3.844 times 10^(11)$ mm. With a calculator, $u(41) approx 2.199 times 10^(11)$ and $u(42) approx 4.398 times 10^(11)$. So $u(41)<3.844 times 10^(11)$ and $u(42)>3.844 times 10^(11)$. *It takes *#{ show math.equation: set text(weight: "bold"); math.bold($42$) };* folds to go beyond the Moon.*
  
  After $41$ folds, the thickness is about $219 thin 902$ km: we are only a little more than halfway there. The last fold does all the rest!]]
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 4), "1)"),))[The area of the A4 sheet is $21 times 29.7=623.7$ cm²: $v( 0 ) = 623.7$. With each fold, the area is divided by $2$: we go from one term to the next by always multiplying by $0.5$. The sequence $v$ is geometric, with common ratio $0.5$. *So *#{ show math.equation: set text(weight: "bold"); math.bold($v(n)=623.7 times 0.5^n$) };*.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [After $10$ folds:])[#align(center)[#ubu-calcul[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$v(10)$], [$=$], [$623.7 times 0.5^(10) approx 0.6$], [],
    [$u(10)$], [$=$], [$0.1 times 2^(10)=102.4$], []
  )]]
  
  *The area would be about *#{ show math.equation: set text(weight: "bold"); math.bold($0.6$) };* cm² and the thickness *#{ show math.equation: set text(weight: "bold"); math.bold($102.4$) };* mm, or about *#{ show math.equation: set text(weight: "bold"); math.bold($10.2$) };* cm.* The sheet would be smaller than a square with sides of $1$ cm, and $10$ cm high. *So a real sheet cannot be folded as many times as you like: it becomes too small and too thick.*
  
  In 2002, the American Britney Gallivan, then a high school student, managed $12$ folds with a very long strip of paper. With paper $0.1$ mm thick, this would give $u(12)=0.1 times 2^(12)=409.6$ mm, or a thickness of about $41$ cm.]]
]
]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[3]],
    [#text(weight: "bold")[The water lily that doubles every day \[guided\]]],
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
  The idea: the area doubles every day. So the day before, it was half as large. To answer, we go back in time.
  ]
  
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 1), "1)"),))[At the end of the 30th day, the lake is covered. The day before, the area was half as large. *The water lily covers half of the lake at the end of the 29th day.*]
  #ubu-item(numbering("a)", 2), w: "a)")[One day earlier, it is half as much again, and half of a half is a quarter. *The water lily covers a quarter of the lake at the end of the 28th day.*]
  #ubu-item(numbering("a)", 3), w: "a)")[The other water lily grows by the same area every day. After half the time, it has done half the work: *it covers half of the lake on the 15th day*.
  
  *In question a), someone might answer "the 15th day".* They are imagining steady growth, like that of an arithmetic sequence. But here, the area doubles every day: the growth is exponential.]]
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 2), "1)"),))[When we go back one day, the area is divided by $2$: we go from one term to the next by always multiplying by $0.5$. *The sequence *#{ show math.equation: set text(weight: "bold"); math.bold($v$) };* is geometric, with common ratio *#{ show math.equation: set text(weight: "bold"); math.bold($0.5$) };*.* Its first term is $v( 0 ) = 1$. *So *#{ show math.equation: set text(weight: "bold"); math.bold($v(k)=0.5^k$) };*.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [The 25th day is $5$ days before the 30th:])[$ v(5)=0.5^5=frac(1, 32)=0.031 thin 25 $
  
  *The water lily covers *#{ show math.equation: set text(weight: "bold"); math.bold($display(frac(1, 32))$) };* of the lake, or about *#{ show math.equation: set text(weight: "bold"); math.bold($3.1$) };* %.*]
  #ubu-item(numbering("a)", 3), w: "a)")[The sequence $v$ is decreasing, because its terms are strictly positive and its common ratio $0.5$ is less than $1$. With a calculator, $v(6) approx 0.0156$ and $v(7) approx 0.0078$. So $v(6)>0.01$ and $v(7)<0.01$. *The smallest whole number is *#{ show math.equation: set text(weight: "bold"); math.bold($k = 7$) };*.*
  
  Seven days before the 30th is the 23rd day. *At the end of the 23rd day, the water lily covers less than *#{ show math.equation: set text(weight: "bold"); math.bold($1$) };* % of the lake.* Nobody is worried, and yet there is only one week left!
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Here is the percentage of the lake covered at the end of each day, from the 22nd to the 30th.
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
    content((6.5, 0.08), anchor: "south-east", text(size: 7.5pt, "day"))
    // titre axe y
    content((0.1, 5.175), anchor: "south-west", text(size: 7.5pt, "lake covered (%)"))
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
  
  Almost everything happens in the last few days.]]
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 3), "1)"),))[With two water lilies at the start, the area is twice as large every day as in the riddle. It is like being one day ahead. *The lake is covered at the end of the 29th day.* This is only one day sooner!]
  #ubu-item(numbering("a)", 2), w: "a)")[At the end of the 30th day, the water lily covers half of the large lake. It doubles once more. *The large lake is covered at the end of the 31st day.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 3), w: "a)", tete: [At the end of the 30th day, the water lily covers one thousandth of the lake. Its area must still be multiplied by $1 thin 000$. So we look for a power of $2$:])[#align(center)[#ubu-calcul[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$2^9$], [$=$], [$512<1 thin 000$], [],
    [$2^(10)$], [$=$], [$1 thin 024>1 thin 000$], []
  )]]
  
  Nine more days are not enough, ten days are enough. *The lake becomes fully covered during the 40th day.* A lake $1 thin 000$ times as large only gives $10$ more days.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 4), "1)"),), tete: [At the end of the 28th day, the water lily covers a quarter of the lake. A quarter of it is left:])[$ frac(1, 4) times frac(1, 4)=frac(1, 16) $
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  After that, the fraction covered doubles every day.
  ]
  
  #table(
    columns: 6,
    align: (left, left, left, left, left, left),
    table.header([*Day*], [*$28$*], [*$29$*], [*$30$*], [*$31$*], [*$32$*]),
    [Fraction of the lake], [$1/16$], [$1/8$], [$1/4$], [$1/2$], [$1$]
  )
  
  *The lake is covered at the end of the 32nd day. Only *#{ show math.equation: set text(weight: "bold"); math.bold($2$) };* days have been gained.*]
  #ubu-item(numbering("a)", 2), w: "a)")[Doubling means multiplying by $2$. Taking away $40$ % means keeping $60$ %, so multiplying by $0.6$. And $2 times 0.6=1.2$. *From one evening to the next, the area is multiplied by *#{ show math.equation: set text(weight: "bold"); math.bold($1.2$) };*: the water lily still gains *#{ show math.equation: set text(weight: "bold"); math.bold($20$) };* % per day.* It grows more slowly, but it will cover the lake in the end.]
  #ubu-item(numbering("a)", 3), w: "a)")[Taking away $60$ % means multiplying by $0.4$. And $2 times 0.4=0.8$. *From one evening to the next, the area is multiplied by *#{ show math.equation: set text(weight: "bold"); math.bold($0.8$) };*: the water lily loses *#{ show math.equation: set text(weight: "bold"); math.bold($20$) };* % per day.* This time, it shrinks.
  
  For the area to stay the same, we must take away every evening what has grown during the day, that is half: $2 times 0.5=1$. *We must pull out *#{ show math.equation: set text(weight: "bold"); math.bold($50$) };* % of the area every evening.*]]
]
]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[4]],
    [#text(weight: "bold")[The water lily that doubles every day \[autonomous\]]],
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
  The idea: the area doubles every day. So the day before, it was half as large. To answer, we go back in time.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)")[At the end of the 30th day, the lake is covered. The day before, the area was half as large. *The water lily covers half of the lake at the end of the 29th day.* People often answer "the 15th day", because they imagine that the area grows by the same amount every day. This is not the case here: it doubles.]
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 2), "1)"),))[When we go back one day, the area is divided by $2$: we go from one term to the next by always multiplying by $0.5$. *The sequence *#{ show math.equation: set text(weight: "bold"); math.bold($v$) };* is geometric, with common ratio *#{ show math.equation: set text(weight: "bold"); math.bold($0.5$) };*.* Its first term is $v( 0 ) = 1$. *So *#{ show math.equation: set text(weight: "bold"); math.bold($v(k)=0.5^k$) };*.*]
  #ubu-item(numbering("a)", 2), w: "a)")[The sequence $v$ is decreasing, because its terms are strictly positive and its common ratio $0.5$ is less than $1$. With a calculator, $v(6) approx 0.0156$ and $v(7) approx 0.0078$. So $v(6)>0.01$ and $v(7)<0.01$.
  
  Seven days before the 30th is the 23rd day: the water lily covers about $0.8$ % of the lake. The next day, it covers about $1.6$ %. *It exceeds *#{ show math.equation: set text(weight: "bold"); math.bold($1$) };* % of the lake for the first time at the end of the 24th day.*
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  For $23$ days, the water lily goes almost unnoticed. One week later, it covers the whole lake!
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
    content((6.5, 0.08), anchor: "south-east", text(size: 7.5pt, "day"))
    // titre axe y
    content((0.1, 5.175), anchor: "south-west", text(size: 7.5pt, "lake covered (%)"))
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
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 3), "1)"),))[With two water lilies at the start, the area is twice as large every day as in the riddle. It is like being one day ahead. *The lake is covered at the end of the 29th day.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [At the end of the 30th day, the water lily covers one thousandth of the lake. Its area must still be multiplied by $1 thin 000$. So we look for a power of $2$:])[#align(center)[#ubu-calcul[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$2^9$], [$=$], [$512<1 thin 000$], [],
    [$2^(10)$], [$=$], [$1 thin 024>1 thin 000$], []
  )]]
  
  Nine more days are not enough, ten days are enough. *The lake becomes fully covered during the 40th day.* A lake $1 thin 000$ times as large only gives $10$ more days.]]
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 4), "1)"),))[Doubling means multiplying by $2$. Taking away $40$ % means keeping $60$ %, so multiplying by $0.6$. And $2 times 0.6=1.2$. *From one evening to the next, the area is multiplied by *#{ show math.equation: set text(weight: "bold"); math.bold($1.2$) };*: the water lily still gains *#{ show math.equation: set text(weight: "bold"); math.bold($20$) };* % per day.* It will cover the lake in the end.]
  #ubu-item(numbering("a)", 2), w: "a)")[Taking away $60$ % means multiplying by $0.4$. And $2 times 0.4=0.8$. *From one evening to the next, the area is multiplied by *#{ show math.equation: set text(weight: "bold"); math.bold($0.8$) };*: the water lily loses *#{ show math.equation: set text(weight: "bold"); math.bold($20$) };* % per day.* This time, it shrinks.]
  #ubu-item(numbering("a)", 3), w: "a)")[We must take away every evening what has grown during the day, that is half: $2 times 0.5=1$. *We must pull out *#{ show math.equation: set text(weight: "bold"); math.bold($50$) };* % of the area every evening.*]]
]
]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[5]],
    [#text(weight: "bold")[How many ancestors a thousand years ago? \[guided\]]],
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
  The idea: with each generation, the number of ancestors doubles. If we go back far enough, we find more ancestors than people on Earth. So the same person must be counted several times.
  ]
  
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 1), "1)"),))[Each ancestor has $2$ parents: from one generation to the one before, the number of ancestors doubles. *We find *#{ show math.equation: set text(weight: "bold"); math.bold($u( 2 ) = 4$) };*, *#{ show math.equation: set text(weight: "bold"); math.bold($u( 3 ) = 8$) };* and *#{ show math.equation: set text(weight: "bold"); math.bold($u( 4 ) = 16$) };*.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [We go from one term to the next by always multiplying by $2$. *The sequence *#{ show math.equation: set text(weight: "bold"); math.bold($u$) };* is geometric, with common ratio *#{ show math.equation: set text(weight: "bold"); math.bold($2$) };*.* Its first term is $u( 1 ) = 2$. To go from term $1$ to term $n$, we multiply by $2$ a total of $n - 1$ times:])[#align(center)[#ubu-calcul[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$u(n)$], [$=$], [$2 times 2^(n-1)$], [],
    [], [$=$], [$2^n$], []
  )]]]
  #ubu-item(numbering("a)", 3), w: "a)")[$u(10)=2^(10)=1 thin 024$, and $10 times 25=250$. *About *#{ show math.equation: set text(weight: "bold"); math.bold($250$) };* years ago, this gives *#{ show math.equation: set text(weight: "bold"); math.bold($1 thin 024$) };* ancestors.*]]
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 2), "1)"),))[$1 thin 000 div 25=40$. *There are *#{ show math.equation: set text(weight: "bold"); math.bold($40$) };* generations in *#{ show math.equation: set text(weight: "bold"); math.bold($1 thin 000$) };* years.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [We want $u(40)=2^(40)$. We group the factors in tens:])[#align(center)[#ubu-calcul[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$2^(40)$], [$=$], [$(2^(10))^4$], [],
    [], [], [$approx (10^3)^4$], [],
    [], [], [$approx 10^(12)$], []
  )]]
  
  *The formula gives about *#{ show math.equation: set text(weight: "bold"); math.bold($10^(12)$) };* ancestors, that is a thousand billion.* The calculator shows $2^(40) approx 1.1 times 10^(12)$.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 3), w: "a)", tete: [$300$ million is $3 times 10^8$. We divide:])[$ frac(1.1 times 10^(12), 3 times 10^8) approx 3 thin 700 $
  
  *We find more than *#{ show math.equation: set text(weight: "bold"); math.bold($3 thin 000$) };* times as many ancestors as people on Earth. This is impossible!*]]
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 3), "1)"),))[The sequence $u$ is increasing, because its terms are strictly positive and its common ratio $2$ is greater than $1$. With a calculator, $u(28)=268 thin 435 thin 456$ and $u(29)=536 thin 870 thin 912$. So $u(28)<300 thin 000 thin 000$ and $u(29)>300 thin 000 thin 000$. *The first generation to exceed *#{ show math.equation: set text(weight: "bold"); math.bold($300$) };* million is generation *#{ show math.equation: set text(weight: "bold"); math.bold($29$) };*.*]
  #ubu-item(numbering("a)", 2), w: "a)")[$29 times 25=725$. *This is *#{ show math.equation: set text(weight: "bold"); math.bold($725$) };* years before us.*]
  #ubu-item(numbering("a)", 3), w: "a)")[$1 thin 000 div 30 approx 33.3$: there are $33$ complete generations. With a calculator, $2^(33) approx 8.6 times 10^9$, or more than $8$ billion ancestors. This is still nearly $30$ times the population of the Earth at that time. *The problem does not disappear: changing the length of a generation does not solve anything.*]]
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 4), "1)"),))[*We count *#{ show math.equation: set text(weight: "bold"); math.bold($2$) };* parents, *#{ show math.equation: set text(weight: "bold"); math.bold($4$) };* grandparents, but only *#{ show math.equation: set text(weight: "bold"); math.bold($6$) };* great-grandparents.* The first two numbers are indeed $u( 1 )$ and $u( 2 )$. But $u( 3 ) = 8$: there are $2$ people missing.
  
  The tree does have $8$ places for great-grandparents. But the two people in orange each fill $2$ places, one on each parent's side.]
  #ubu-item(numbering("a)", 2), w: "a)")[Each of these $6$ people has $2$ parents, and $6 times 2=12$. *In generation *#{ show math.equation: set text(weight: "bold"); math.bold($4$) };*, there are *#{ show math.equation: set text(weight: "bold"); math.bold($12$) };* different ancestors, instead of *#{ show math.equation: set text(weight: "bold"); math.bold($u( 4 ) = 16$) };*.*]
  #ubu-item(numbering("a)", 3), w: "a)")[*The formula counts the places in the tree, not the people.* It assumes that all the ancestors are different.
  
  A thousand years ago, the tree has about a thousand billion places, for a few hundred million people. So the same person fills a very large number of places. And if we take two people at random, they have common ancestors: we are all distant cousins.]]
]
]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[6]],
    [#text(weight: "bold")[How many ancestors a thousand years ago? \[autonomous\]]],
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
  The idea: with each generation, the number of ancestors doubles. If we go back far enough, we find more ancestors than people on Earth. So the same person must be counted several times.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)", tete: [Each ancestor has $2$ parents: we go from one term to the next by always multiplying by $2$. *The sequence *#{ show math.equation: set text(weight: "bold"); math.bold($u$) };* is geometric, with common ratio *#{ show math.equation: set text(weight: "bold"); math.bold($2$) };*.* Its first term is $u( 1 ) = 2$. To go from term $1$ to term $n$, we multiply by $2$ a total of $n - 1$ times:])[#align(center)[#ubu-calcul[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$u(n)$], [$=$], [$2 times 2^(n-1)$], [],
    [], [$=$], [$2^n$], []
  )]]
  
  *So *#{ show math.equation: set text(weight: "bold"); math.bold($u(n)=2^n$) };*.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 2), "1)"),), tete: [$1 thin 000 div 25=40$: there are $40$ generations in $1 thin 000$ years. With a calculator, $u(40)=2^(40) approx 1.1 times 10^(12)$. *The formula gives more than a thousand billion ancestors.* We compare with $300$ million, that is $3 times 10^8$:])[$ frac(1.1 times 10^(12), 3 times 10^8) approx 3 thin 700 $
  
  *This is more than *#{ show math.equation: set text(weight: "bold"); math.bold($3 thin 000$) };* times the population of the Earth. This is impossible!*]
  #ubu-item(numbering("a)", 2), w: "a)")[The sequence $u$ is increasing, because its terms are strictly positive and its common ratio $2$ is greater than $1$. With a calculator, $u(28)=268 thin 435 thin 456$ and $u(29)=536 thin 870 thin 912$. So $u(28)<300 thin 000 thin 000$ and $u(29)>300 thin 000 thin 000$. *The first generation to exceed *#{ show math.equation: set text(weight: "bold"); math.bold($300$) };* million is generation *#{ show math.equation: set text(weight: "bold"); math.bold($29$) };*.* Since $29 times 25=725$, *this is *#{ show math.equation: set text(weight: "bold"); math.bold($725$) };* years before us*.]]
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 3), "1)"),))[*We count *#{ show math.equation: set text(weight: "bold"); math.bold($6$) };* different great-grandparents, instead of *#{ show math.equation: set text(weight: "bold"); math.bold($u( 3 ) = 8$) };*.* The tree does have $8$ places. But the two people in orange each fill $2$ places, one on each parent's side.]
  #ubu-item(numbering("a)", 2), w: "a)")[Each of these $6$ people has $2$ parents, and $6 times 2=12$. *In generation *#{ show math.equation: set text(weight: "bold"); math.bold($4$) };*, there are *#{ show math.equation: set text(weight: "bold"); math.bold($12$) };* different ancestors, instead of *#{ show math.equation: set text(weight: "bold"); math.bold($u( 4 ) = 16$) };*.*]]
  #ubu-item(numbering("1)", 4), w: "1)")[*The formula counts the places in the tree, not the people.* It assumes that all the ancestors are different.
  
  A thousand years ago, the tree has about a thousand billion places, for a few hundred million people. So the same person fills a very large number of places. And if we take two people at random, they have common ancestors: we are all distant cousins.]
]
]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, sticky: true, above: 3.5em, below: 1em)[
  #text(fill: rgb("#fc8f1b"), weight: "bold", size: 1.15em)[#smallcaps[When growth runs away]]
  #v(-0.6em)
  #line(length: 100%, stroke: 1.2pt + rgb("#fc8f1b"))
]

#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[7]],
    [#text(weight: "bold")[The Ponzi scheme \[guided\]]],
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
  The idea: to keep his promise, the fraudster needs more new investors each month than the month before. This number grows exponentially, whereas the population is limited.
  ]
  
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 1), "1)"),))[$160 times 1 thin 000=160 thin 000$ and $160 times 1 thin 500=240 thin 000$. *The fraudster receives *#{ show math.equation: set text(weight: "bold"); math.bold($160 thin 000$) };* € and must pay back *#{ show math.equation: set text(weight: "bold"); math.bold($240 thin 000$) };* € one month later.*]
  #ubu-item(numbering("a)", 2), w: "a)")[Each new investor brings in $1 thin 000$ €, and $240 thin 000 div 1 thin 000=240$. *He needs *#{ show math.equation: set text(weight: "bold"); math.bold($240$) };* new investors in month *#{ show math.equation: set text(weight: "bold"); math.bold($1$) };*: *#{ show math.equation: set text(weight: "bold"); math.bold($p( 1 ) = 240$) };*.*]
  #ubu-item(numbering("a)", 3), w: "a)")[In month $2$, he must pay $240$ investors: $240 times 1 thin 500=360 thin 000$. He needs $360$ new investors. In month $3$, he must pay these $360$ investors: $360 times 1 thin 500=540 thin 000$. *So *#{ show math.equation: set text(weight: "bold"); math.bold($p( 2 ) = 360$) };* and *#{ show math.equation: set text(weight: "bold"); math.bold($p( 3 ) = 540$) };*.*]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 2), "1)"),), tete: [In month $n + 1$, the fraudster receives $1 thin 000$ € from each of the $p( n + 1 )$ new investors. With this money, he pays exactly $1 thin 500$ € to each of the $p( n )$ investors of month $n$. *So *#{ show math.equation: set text(weight: "bold"); math.bold($1 thin 000 times p(n+1)=1 thin 500 times p(n)$) };*.* We divide by $1 thin 000$:])[$ p(n+1)=1.5 times p(n) $
  
  We go from one term to the next by always multiplying by $1.5$. *The sequence *#{ show math.equation: set text(weight: "bold"); math.bold($p$) };* is geometric, with common ratio *#{ show math.equation: set text(weight: "bold"); math.bold($1.5$) };*.* Multiplying by $1.5$ means increasing by $50$ %: this is the promised gain.]
  #ubu-item(numbering("a)", 2), w: "a)")[The first term is $p( 0 ) = 160$. *So *#{ show math.equation: set text(weight: "bold"); math.bold($p(n)=160 times 1.5^n$) };*.*]
  #ubu-item(numbering("a)", 3), w: "a)")[With a calculator, $p(12)=160 times 1.5^(12) approx 20 thin 759$. *About *#{ show math.equation: set text(weight: "bold"); math.bold($20 thin 759$) };* new investors are needed in month *#{ show math.equation: set text(weight: "bold"); math.bold($12$) };* alone.* The model does not always give a whole number: we round.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 3), w: "1)", tete: [The sequence $p$ is increasing, because its terms are strictly positive and its common ratio $1.5$ is greater than $1$.])[#ubu-item(numbering("a)", 1), w: "a)")[With a calculator, $p(15) approx 70 thin 063$ and $p(16) approx 105 thin 095$. So $p(15)<100 thin 000$ and $p(16)>100 thin 000$. *It is month *#{ show math.equation: set text(weight: "bold"); math.bold($16$) };*.*]
  #ubu-item(numbering("a)", 2), w: "a)")[$8$ billion is $8 times 10^9$. With a calculator, $p(43) approx 5.97 times 10^9$ and $p(44) approx 8.96 times 10^9$. So $p(43)<8 times 10^9$ and $p(44)>8 times 10^9$. *It is month *#{ show math.equation: set text(weight: "bold"); math.bold($44$) };*, less than *#{ show math.equation: set text(weight: "bold"); math.bold($4$) };* years after the start.*]
  #ubu-item(numbering("a)", 3), w: "a)")[*No, this is not bad luck.* By month $44$ at the latest, the scheme would need more new investors than there are people on Earth. *The collapse is certain from the very first day.* We do not know when it will happen, but it will happen.]]
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 4), "1)"),))[The investors of month $5$ were due to be paid in month $6$. Nobody comes, so they are never paid. Now $p( 4 ) = 1.5 times 540 = 810$ and $p( 5 ) = 1.5 times 810 = 1215$. Each of them loses the $1 thin 000$ € they paid in, and $1 thin 215 times 1 thin 000=1 thin 215 thin 000$. *The *#{ show math.equation: set text(weight: "bold"); math.bold($1 thin 215$) };* investors of month *#{ show math.equation: set text(weight: "bold"); math.bold($5$) };* lose *#{ show math.equation: set text(weight: "bold"); math.bold($1 thin 215 thin 000$) };* € in total.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [The investors of months $0$ to $4$ have been paid:])[$ 160+240+360+540+810=2 thin 110 $
  
  Each of them paid in $1 thin 000$ € and received $1 thin 500$ €: a gain of $500$ €. Now $2 thin 110 times 500=1 thin 055 thin 000$. *The *#{ show math.equation: set text(weight: "bold"); math.bold($2 thin 110$) };* investors who were paid gained *#{ show math.equation: set text(weight: "bold"); math.bold($1 thin 055 thin 000$) };* € in total.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 3), w: "a)", tete: [$1 thin 215 thin 000-1 thin 055 thin 000=160 thin 000$. The losers lost $160 thin 000$ € more than the others gained.])[#table(
    columns: 4,
    align: (left, left, left, left),
    table.header([*People*], [*Number*], [*For each one (€)*], [*Total (€)*]),
    [Investors of months $0$ to $4$], [$2 thin 110$], [$+500$], [$+1 thin 055 thin 000$],
    [Investors of month $5$], [$1 thin 215$], [$-1 thin 000$], [$-1 thin 215 thin 000$],
    [Fraudster], [$1$], [$+160 thin 000$], [$+160 thin 000$]
  )
  
  *The difference is in the fraudster's pocket: it is the money paid in during month *#{ show math.equation: set text(weight: "bold"); math.bold($0$) };*.* The sum of the three totals is $0$. No wealth has been created: everything that some people gain, others lose.]]
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 5), "1)"),))[Each investor pays in $1 thin 000$ € and receives $10$ % more. Increasing by $10$ % means multiplying by $1.1$: they receive $1 thin 100$ €. The same reasoning as in question 2) gives $1 thin 000 times q(n+1)=1 thin 100 times q(n)$, so $q(n+1)=1.1 times q(n)$. We go from one term to the next by always multiplying by $1.1$: the sequence $q$ is geometric, with common ratio $1.1$. Its first term is $q( 0 ) = 160$. *So *#{ show math.equation: set text(weight: "bold"); math.bold($q(n)=160 times 1.1^n$) };*.*]
  #ubu-item(numbering("a)", 2), w: "a)")[The sequence $q$ is increasing, because its common ratio $1.1$ is greater than $1$. With a calculator, $q(67) approx 94 thin 936$ and $q(68) approx 104 thin 429$. So $q(67)<100 thin 000$ and $q(68)>100 thin 000$. *It is month *#{ show math.equation: set text(weight: "bold"); math.bold($68$) };*.*]
  #ubu-item(numbering("a)", 3), w: "a)")[*What changes: the collapse may come later.* The scheme needs $100 thin 000$ new investors in month $68$, instead of month $16$. *What does not change: the collapse is certain.* As soon as the common ratio is greater than $1$, the number of investors needed ends up exceeding any population.]]
]
]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[8]],
    [#text(weight: "bold")[The Ponzi scheme \[autonomous\]]],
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
  The idea: to keep his promise, the fraudster needs more new investors each month than the month before. This number grows exponentially, whereas the population is limited.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)", tete: [In month $n + 1$, the fraudster receives $1 thin 000$ € from each of the $p( n + 1 )$ new investors. With this money, he pays exactly $1 thin 500$ € to each of the $p( n )$ investors of month $n$. So $1 thin 000 times p(n+1)=1 thin 500 times p(n)$. We divide by $1 thin 000$:])[$ p(n+1)=1.5 times p(n) $
  
  We go from one term to the next by always multiplying by $1.5$. *The sequence *#{ show math.equation: set text(weight: "bold"); math.bold($p$) };* is geometric, with common ratio *#{ show math.equation: set text(weight: "bold"); math.bold($1.5$) };*.* Its first term is $p( 0 ) = 160$. *So *#{ show math.equation: set text(weight: "bold"); math.bold($p(n)=160 times 1.5^n$) };*.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 2), w: "1)", tete: [The sequence $p$ is increasing, because its terms are strictly positive and its common ratio $1.5$ is greater than $1$. The model does not always give a whole number: we round.])[#ubu-item(numbering("a)", 1), w: "a)")[With a calculator, $p(15) approx 70 thin 063$ and $p(16) approx 105 thin 095$. So $p(15)<100 thin 000$ and $p(16)>100 thin 000$. *It is month *#{ show math.equation: set text(weight: "bold"); math.bold($16$) };*.*]
  #ubu-item(numbering("a)", 2), w: "a)")[$8$ billion is $8 times 10^9$. With a calculator, $p(43) approx 5.97 times 10^9$ and $p(44) approx 8.96 times 10^9$. So $p(43)<8 times 10^9$ and $p(44)>8 times 10^9$. *It is month *#{ show math.equation: set text(weight: "bold"); math.bold($44$) };*, less than *#{ show math.equation: set text(weight: "bold"); math.bold($4$) };* years after the start.*
  
  At that point, the scheme would need more new investors than there are people on Earth. *So the scheme is bound to collapse. This is not bad luck: it is certain from the very first day.*]]
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 3), "1)"),))[The investors of month $5$ were due to be paid in month $6$: they never are. The numbers of investors in months $0$ to $5$ are $160$, $240$, $360$, $540$, $810$ and $1 thin 215$. Each investor of month $5$ loses the $1 thin 000$ € they paid in, and $1 thin 215 times 1 thin 000=1 thin 215 thin 000$. #{ show math.equation: set text(weight: "bold"); math.bold($1 thin 215$) };* investors lose their money, *#{ show math.equation: set text(weight: "bold"); math.bold($1 thin 215 thin 000$) };* € in total.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [The investors of months $0$ to $4$ have been paid:])[$ 160+240+360+540+810=2 thin 110 $
  
  Each of them gains $500$ €, and $2 thin 110 times 500=1 thin 055 thin 000$. *The other investors gained *#{ show math.equation: set text(weight: "bold"); math.bold($1 thin 055 thin 000$) };* € in total.*
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Now $1 thin 215 thin 000-1 thin 055 thin 000=160 thin 000$. *The difference, *#{ show math.equation: set text(weight: "bold"); math.bold($160 thin 000$) };* €, is in the fraudster's pocket: it is the money paid in during month *#{ show math.equation: set text(weight: "bold"); math.bold($0$) };*.*
  ]
  
  #table(
    columns: 4,
    align: (left, left, left, left),
    table.header([*People*], [*Number*], [*For each one (€)*], [*Total (€)*]),
    [Investors of months $0$ to $4$], [$2 thin 110$], [$+500$], [$+1 thin 055 thin 000$],
    [Investors of month $5$], [$1 thin 215$], [$-1 thin 000$], [$-1 thin 215 thin 000$],
    [Fraudster], [$1$], [$+160 thin 000$], [$+160 thin 000$]
  )
  
  The sum of the three totals is $0$. No wealth has been created: everything that some people gain, others lose.]]
  #ubu-item(numbering("1)", 4), w: "1)")[Increasing by $10$ % means multiplying by $1.1$: each investor receives $1 thin 100$ €. The same reasoning as in question 1) gives $1 thin 000 times q(n+1)=1 thin 100 times q(n)$, so $q(n+1)=1.1 times q(n)$. The sequence $q$ is geometric, with common ratio $1.1$, and $q( 0 ) = 160$. *So *#{ show math.equation: set text(weight: "bold"); math.bold($q(n)=160 times 1.1^n$) };*.*
  
  The sequence $q$ is increasing, because its common ratio $1.1$ is greater than $1$. With a calculator, $q(67) approx 94 thin 936$ and $q(68) approx 104 thin 429$. So $q(67)<100 thin 000$ and $q(68)>100 thin 000$. *It is month *#{ show math.equation: set text(weight: "bold"); math.bold($68$) };*.*
  
  *No, this scheme is not any safer: the collapse may come later, but it is certain.* As soon as the common ratio is greater than $1$, the number of investors needed ends up exceeding any population.]
]
]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[9]],
    [#text(weight: "bold")[Malthus: population and resources \[guided\]]],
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
  The idea: the population is multiplied at each step, whereas the food only increases by the same amount. Exponential growth always ends up overtaking linear growth.
  ]
  
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 1), "1)"),), tete: [For $p$, we multiply by $2$ each time. For $r$, we add $1$ each time.])[#table(
    columns: 6,
    align: (left, left, left, left, left, left),
    table.header([*$n$*], [*$0$*], [*$1$*], [*$2$*], [*$3$*], [*$4$*]),
    [$p(n)$], [$1$], [$2$], [$4$], [$8$], [$16$],
    [$r(n)$], [$1$], [$2$], [$3$], [$4$], [$5$]
  )]
  #ubu-item(numbering("a)", 2), w: "a)")[For $p$, we go from one term to the next by always multiplying by $2$. *The sequence *#{ show math.equation: set text(weight: "bold"); math.bold($p$) };* is geometric, with common ratio *#{ show math.equation: set text(weight: "bold"); math.bold($2$) };*.* Its first term is $p( 0 ) = 1$, so #{ show math.equation: set text(weight: "bold"); math.bold($p(n)=2^n$) };.
  
  For $r$, we go from one term to the next by always adding $1$. *The sequence *#{ show math.equation: set text(weight: "bold"); math.bold($r$) };* is arithmetic, with common difference *#{ show math.equation: set text(weight: "bold"); math.bold($1$) };*.* Its first term is $r( 0 ) = 1$, so #{ show math.equation: set text(weight: "bold"); math.bold($r( n ) = 1 + n$) };.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 3), w: "a)", tete: [We also work out $p( 5 ) = 32$ and $r( 5 ) = 6$.])[#import "@preview/cetz:0.3.0"
  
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
    content((6.5, 0.08), anchor: "south-east", text(size: 7.5pt, "periods of 25 years"))
    // titre axe y
    content((0.1, 5.175), anchor: "south-west", text(size: 7.5pt, "population p, food r"))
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
  
  The points of $r$ lie on a straight line. Those of $p$ go up faster and faster. *The two sequences are equal for *#{ show math.equation: set text(weight: "bold"); math.bold($n = 0$) };* and *#{ show math.equation: set text(weight: "bold"); math.bold($n = 1$) };*, then the population very quickly moves away from the food.*]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 2), "1)"),), tete: [We divide the food by the population:])[#align(center)[#ubu-calcul[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$display(frac(r(1), p(1)))$], [$=$], [$display(frac(2, 2))=1$], [],
    [$display(frac(r(2), p(2)))$], [$=$], [$display(frac(3, 4))=0.75$], [],
    [$display(frac(r(4), p(4)))$], [$=$], [$display(frac(5, 16))=0.3125$], []
  )]]
  
  *Each person's share is *#{ show math.equation: set text(weight: "bold"); math.bold($1$) };*, then *#{ show math.equation: set text(weight: "bold"); math.bold($0.75$) };*, then *#{ show math.equation: set text(weight: "bold"); math.bold($0.3125$) };*.* After $4$ periods, each person has less than a third of their share at the start.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [$200 div 25=8$: this makes $8$ periods. The population is $p(8)=2^8=256$ and the food is $r( 8 ) = 1 + 8 = 9$. So:])[$ frac(r(8), p(8))=frac(9, 256) approx 0.035 $
  
  *After *#{ show math.equation: set text(weight: "bold"); math.bold($200$) };* years, each person would only have about *#{ show math.equation: set text(weight: "bold"); math.bold($3.5$) };* % of their share at the start.*]
  #ubu-item(numbering("a)", 3), w: "a)")[$300 div 25=12$: this makes $12$ periods. $p(12)=2^(12)=4 thin 096$ and $r( 12 ) = 1 + 12 = 13$. *After *#{ show math.equation: set text(weight: "bold"); math.bold($300$) };* years, the population would be *#{ show math.equation: set text(weight: "bold"); math.bold($4 thin 096$) };* times as large, and the food only *#{ show math.equation: set text(weight: "bold"); math.bold($13$) };* times.*]]
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 3), "1)"),))[Increasing by $3$ % means multiplying by $1.03$. We go from one term to the next by always multiplying by $1.03$: the sequence $a$ is geometric, with common ratio $1.03$. Its first term is $a( 0 ) = 10$. *So *#{ show math.equation: set text(weight: "bold"); math.bold($a(n)=10 times 1.03^n$) };*.*
  
  Every year, we add $0.6$: the sequence $b$ is arithmetic, with common difference $0.6$. Its first term is $b( 0 ) = 15$. *So *#{ show math.equation: set text(weight: "bold"); math.bold($b( n ) = 15 + 0.6 n$) };*.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [Here are some values, rounded to two decimal places. The last row gives the gap $b( n ) - a( n )$.])[#table(
    columns: 6,
    align: (left, left, left, left, left, left),
    table.header([*$n$*], [*$0$*], [*$20$*], [*$40$*], [*$51$*], [*$52$*]),
    [$a(n)$], [$10$], [$18.06$], [$32.62$], [$45.15$], [$46.51$],
    [$b(n)$], [$15$], [$27$], [$39$], [$45.6$], [$46.2$],
    [Gap], [$5$], [$8.94$], [$6.38$], [$0.45$], [$-0.31$]
  )
  
  *The gap grows at first, then it shrinks.* At the beginning, the population gains less than $0.6$ million people per year. But $3$ % of a larger and larger population is more and more people. Once the population exceeds $20$ million, it gains more than $0.6$ million per year, and it catches up with the food.
  
  After $51$ years, there is still enough food: $45.15 < 45.6$. After $52$ years, there is no longer enough: $46.51 > 46.2$. *There is not enough food for the first time after *#{ show math.equation: set text(weight: "bold"); math.bold($52$) };* years.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 3), w: "a)", tete: [It is now possible to feed $30 + 0.6 n$ million people. With a calculator:])[#ubu-item([•], w: "•")[for $n = 65$, the population is $a(65) approx 68.30$ and the food is $30 + 0.6 times 65 = 69$: there is still enough;]
  #ubu-item([•], w: "•")[for $n = 66$, the population is $a(66) approx 70.35$ and the food is $30 + 0.6 times 66 = 69.6$: there is no longer enough.]
  There is not enough food after $66$ years, and $66 - 52 = 14$. *Doubling the food at the start only gives *#{ show math.equation: set text(weight: "bold"); math.bold($14$) };* extra years.*]]
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 4), "1)"),))[From $1800$ to $2025$, there are $225$ years, and $225 div 25=9$. This makes $9$ doublings: $2^9=512$. *There would be *#{ show math.equation: set text(weight: "bold"); math.bold($512$) };* billion people in *#{ show math.equation: set text(weight: "bold"); math.bold($2025$) };*.* This is $64$ times the $8$ billion of $2022$.]
  #ubu-item(numbering("a)", 2), w: "a)")[$8=2^3$: *the population doubled *#{ show math.equation: set text(weight: "bold"); math.bold($3$) };* times*. From $1800$ to $2022$, there are $222$ years, and $222 div 3=74$. *This makes one doubling every *#{ show math.equation: set text(weight: "bold"); math.bold($74$) };* years or so*, and not every $25$ years.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 3), w: "a)", tete: [Here are two reasons.])[#ubu-item([•], w: "•")[*The population did not grow at a constant rate.* Families have fewer children than in the past. Since the late 1960s, the growth of the world population has been slowing down.]
  #ubu-item([•], w: "•")[*Food production increased much faster than expected.*]
  A model is only as good as its assumptions. And no growth at a constant rate lasts for ever.]]
]
]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[10]],
    [#text(weight: "bold")[Malthus: population and resources \[autonomous\]]],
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
  The idea: the population is multiplied at each step, whereas the food only increases by the same amount. Exponential growth always ends up overtaking linear growth.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)")[For $p$, we go from one term to the next by always multiplying by $2$. *The sequence *#{ show math.equation: set text(weight: "bold"); math.bold($p$) };* is geometric, with common ratio *#{ show math.equation: set text(weight: "bold"); math.bold($2$) };*.* Its first term is $p( 0 ) = 1$, so #{ show math.equation: set text(weight: "bold"); math.bold($p(n)=2^n$) };.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  For $r$, we go from one term to the next by always adding $1$. *The sequence *#{ show math.equation: set text(weight: "bold"); math.bold($r$) };* is arithmetic, with common difference *#{ show math.equation: set text(weight: "bold"); math.bold($1$) };*.* Its first term is $r( 0 ) = 1$, so #{ show math.equation: set text(weight: "bold"); math.bold($r( n ) = 1 + n$) };.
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
    content((6.5, 0.08), anchor: "south-east", text(size: 7.5pt, "periods of 25 years"))
    // titre axe y
    content((0.1, 5.175), anchor: "south-west", text(size: 7.5pt, "population p, food r"))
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
  #ubu-item(numbering("1)", 2), w: "1)", tete: [$200 div 25=8$: this makes $8$ periods. The population is $p(8)=2^8=256$ and the food is $r( 8 ) = 1 + 8 = 9$. So:])[$ frac(r(8), p(8))=frac(9, 256) approx 0.035 $
  
  *After *#{ show math.equation: set text(weight: "bold"); math.bold($200$) };* years, each person would only have about *#{ show math.equation: set text(weight: "bold"); math.bold($3.5$) };* % of their share at the start.*]
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 3), "1)"),))[Increasing by $3$ % means multiplying by $1.03$. We go from one term to the next by always multiplying by $1.03$: the sequence $a$ is geometric, with common ratio $1.03$. Its first term is $a( 0 ) = 10$. *So *#{ show math.equation: set text(weight: "bold"); math.bold($a(n)=10 times 1.03^n$) };*.*
  
  Every year, we add $0.6$: the sequence $b$ is arithmetic, with common difference $0.6$. Its first term is $b( 0 ) = 15$. *So *#{ show math.equation: set text(weight: "bold"); math.bold($b( n ) = 15 + 0.6 n$) };*.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [Here are some values, rounded to two decimal places. The last row gives the gap $b( n ) - a( n )$.])[#table(
    columns: 6,
    align: (left, left, left, left, left, left),
    table.header([*$n$*], [*$0$*], [*$20$*], [*$40$*], [*$51$*], [*$52$*]),
    [$a(n)$], [$10$], [$18.06$], [$32.62$], [$45.15$], [$46.51$],
    [$b(n)$], [$15$], [$27$], [$39$], [$45.6$], [$46.2$],
    [Gap], [$5$], [$8.94$], [$6.38$], [$0.45$], [$-0.31$]
  )
  
  The gap grows at first, then it shrinks. This is because $3$ % of a larger and larger population is more and more people. Once the population exceeds $20$ million, it gains more than $0.6$ million people per year, and it catches up with the food.
  
  After $51$ years, there is still enough food: $45.15 < 45.6$. After $52$ years, there is no longer enough: $46.51 > 46.2$. *There is not enough food for the first time after *#{ show math.equation: set text(weight: "bold"); math.bold($52$) };* years.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 3), w: "a)", tete: [It is now possible to feed $30 + 0.6 n$ million people. With a calculator:])[#ubu-item([•], w: "•")[for $n = 65$, the population is $a(65) approx 68.30$ and the food is $30 + 0.6 times 65 = 69$: there is still enough;]
  #ubu-item([•], w: "•")[for $n = 66$, the population is $a(66) approx 70.35$ and the food is $30 + 0.6 times 66 = 69.6$: there is no longer enough.]
  There is not enough food after $66$ years, and $66 - 52 = 14$. *Doubling the food at the start only gives *#{ show math.equation: set text(weight: "bold"); math.bold($14$) };* extra years.*]]
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 4), "1)"),))[From $1800$ to $2025$, there are $225$ years, and $225 div 25=9$. This makes $9$ doublings: $2^9=512$. *There would be *#{ show math.equation: set text(weight: "bold"); math.bold($512$) };* billion people in *#{ show math.equation: set text(weight: "bold"); math.bold($2025$) };*.* This is $64$ times the $8$ billion of $2022$.
  
  In reality, from $1800$ to $2022$, the population went from $1$ to $8$ billion. Since $8=2^3$, it doubled $3$ times in $222$ years. Now $222 div 3=74$: this makes one doubling every $74$ years or so.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [Here are two reasons.])[#ubu-item([•], w: "•")[*The population did not grow at a constant rate.* Families have fewer children than in the past. Since the late 1960s, the growth of the world population has been slowing down.]
  #ubu-item([•], w: "•")[*Food production increased much faster than expected.*]
  A model is only as good as its assumptions. And no growth at a constant rate lasts for ever.]]
]
]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[11]],
    [#text(weight: "bold")[The R0 of an epidemic \[guided\]]],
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
  The idea: everything depends on the average number of people that one infected person infects. If it is greater than $1$, the epidemic grows. If it is less than $1$, it declines.
  ]
  
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 1), "1)"),))[Each infected person infects $3$ others: from one generation to the next, we multiply by $3$. *We find *#{ show math.equation: set text(weight: "bold"); math.bold($c( 1 ) = 30$) };*, *#{ show math.equation: set text(weight: "bold"); math.bold($c( 2 ) = 90$) };* and *#{ show math.equation: set text(weight: "bold"); math.bold($c( 3 ) = 270$) };*.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [We go from one term to the next by always multiplying by $3$. *The sequence *#{ show math.equation: set text(weight: "bold"); math.bold($c$) };* is geometric, with common ratio *#{ show math.equation: set text(weight: "bold"); math.bold($3$) };*.* Its first term is $c( 0 ) = 10$. *So *#{ show math.equation: set text(weight: "bold"); math.bold($c(n)=10 times 3^n$) };*.*])[#import "@preview/cetz:0.3.0"
  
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
    content((6.5, 0.08), anchor: "south-east", text(size: 7.5pt, "generation"))
    // titre axe y
    content((0.1, 5.175), anchor: "south-west", text(size: 7.5pt, "new cases"))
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
  
  The points go up faster and faster: this is exponential growth.]
  #ubu-item(numbering("a)", 3), w: "a)")[$30 div 5=6$: this is generation $6$. Now $c(6)=10 times 3^6=7 thin 290$. *After *#{ show math.equation: set text(weight: "bold"); math.bold($30$) };* days, there are *#{ show math.equation: set text(weight: "bold"); math.bold($7 thin 290$) };* new cases.*]]
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 2), "1)"),))[The sequence $c$ is increasing, because its terms are strictly positive and its common ratio $3$ is greater than $1$. With a calculator, $c(10)=590 thin 490$ and $c(11)=1 thin 771 thin 470$. So $c(10)<1 thin 000 thin 000$ and $c(11)>1 thin 000 thin 000$. *It is generation *#{ show math.equation: set text(weight: "bold"); math.bold($11$) };*. Since *#{ show math.equation: set text(weight: "bold"); math.bold($11 times 5=55$) };*, this is after *#{ show math.equation: set text(weight: "bold"); math.bold($55$) };* days.*]
  #ubu-item(numbering("a)", 2), w: "a)")[$c(15)=10 times 3^(15)=143 thin 489 thin 070$. *This would be more than *#{ show math.equation: set text(weight: "bold"); math.bold($143$) };* million new cases, about twice the population of France.* This is impossible in that country.]
  #ubu-item(numbering("a)", 3), w: "a)")[At the beginning, everyone an infected person meets can catch the disease. Later, an infected person meets more and more people who have already had it and are therefore protected. They infect fewer than $3$ people. People also change their habits. *The number of cases is no longer multiplied by *#{ show math.equation: set text(weight: "bold"); math.bold($3$) };* in each generation: the model is only good at the beginning.*]]
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 3), "1)"),))[$10 times 0.8=8$. *It means that *#{ show math.equation: set text(weight: "bold"); math.bold($10$) };* infected people infect *#{ show math.equation: set text(weight: "bold"); math.bold($8$) };* others on average.* Some of them infect nobody, others infect one or more people.]
  #ubu-item(numbering("a)", 2), w: "a)")[We go from one term to the next by always multiplying by $0.8$: the sequence $d$ is geometric, with common ratio $0.8$. Its first term is $d(0)=1 thin 000$. *So *#{ show math.equation: set text(weight: "bold"); math.bold($d(n)=1 thin 000 times 0.8^n$) };*.* Its terms are strictly positive and its common ratio is less than $1$: *the sequence *#{ show math.equation: set text(weight: "bold"); math.bold($d$) };* is decreasing, the epidemic declines*.
  
  If each infected person infected exactly $1$ person, the common ratio would be $1$. *The sequence would be constant: there would always be *#{ show math.equation: set text(weight: "bold"); math.bold($1 thin 000$) };* new cases.* The number $1$ is the borderline between an epidemic that grows and an epidemic that declines.]
  #ubu-item(numbering("a)", 3), w: "a)")[With a calculator, $d(20) approx 11.5$ and $d(21) approx 9.2$. So $d(20)>10$ and $d(21)<10$. The sequence $d$ is decreasing. *It is generation *#{ show math.equation: set text(weight: "bold"); math.bold($21$) };*. Since *#{ show math.equation: set text(weight: "bold"); math.bold($21 times 5=105$) };*, this is after *#{ show math.equation: set text(weight: "bold"); math.bold($105$) };* days.*]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 4), "1)"),), tete: [$50$ % is $0.5$ and $70$ % is $0.7$:])[#align(center)[#ubu-calcul[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$3 times (1-0.5)$], [$=$], [$1.5$], [],
    [$3 times (1-0.7)$], [$=$], [$0.9$], []
  )]]
  
  *With *#{ show math.equation: set text(weight: "bold"); math.bold($50$) };* % of people protected, an infected person infects *#{ show math.equation: set text(weight: "bold"); math.bold($1.5$) };* others on average: the epidemic keeps growing. With *#{ show math.equation: set text(weight: "bold"); math.bold($70$) };* %, they infect *#{ show math.equation: set text(weight: "bold"); math.bold($0.9$) };*: it declines.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [The epidemic declines when this number is less than $1$:])[#align(center)[#ubu-calcul[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$3(1-x)$], [$<$], [$1$], [],
    [$3-3x$], [$<$], [$1$], [],
    [$2$], [$<$], [$3x$], [],
    [$display(frac(2, 3))$], [$<$], [$x$], []
  )]]
  
  Now $display(frac(2, 3)) approx 0.667$. *The epidemic declines as soon as more than two thirds of the population are protected.* Two thirds is a little less than $67$ %.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 3), w: "a)", tete: [We replace $3$ with $15$:])[#align(center)[#ubu-calcul[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$15(1-x)$], [$<$], [$1$], [],
    [$15-15x$], [$<$], [$1$], [],
    [$14$], [$<$], [$15x$], [],
    [$display(frac(14, 15))$], [$<$], [$x$], []
  )]]
  
  Now $display(frac(14, 15)) approx 0.933$. *For measles, more than *#{ show math.equation: set text(weight: "bold"); math.bold($93.3$) };* % of people must be protected.*
  
  The more contagious the disease, the more people must be protected. Those who are protected also protect those who cannot be: this is herd immunity.]]
]
]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[12]],
    [#text(weight: "bold")[The R0 of an epidemic \[autonomous\]]],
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
  The idea: everything depends on the average number of people that one infected person infects. If it is greater than $1$, the epidemic grows. If it is less than $1$, it declines.
  ]
  
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 1), "1)"),), tete: [We go from one term to the next by always multiplying by $3$. *The sequence *#{ show math.equation: set text(weight: "bold"); math.bold($c$) };* is geometric, with common ratio *#{ show math.equation: set text(weight: "bold"); math.bold($3$) };*.* Its first term is $c( 0 ) = 10$. *So *#{ show math.equation: set text(weight: "bold"); math.bold($c(n)=10 times 3^n$) };*.*])[#import "@preview/cetz:0.3.0"
  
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
    content((6.5, 0.08), anchor: "south-east", text(size: 7.5pt, "generation"))
    // titre axe y
    content((0.1, 5.175), anchor: "south-west", text(size: 7.5pt, "new cases"))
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
  #ubu-item(numbering("a)", 2), w: "a)")[$30 div 5=6$: this is generation $6$. Now $c(6)=10 times 3^6=7 thin 290$. *After *#{ show math.equation: set text(weight: "bold"); math.bold($30$) };* days, there are *#{ show math.equation: set text(weight: "bold"); math.bold($7 thin 290$) };* new cases.*]
  #ubu-item(numbering("a)", 3), w: "a)")[The sequence $c$ is increasing, because its terms are strictly positive and its common ratio $3$ is greater than $1$. With a calculator, $c(10)=590 thin 490$ and $c(11)=1 thin 771 thin 470$. So $c(10)<1 thin 000 thin 000$ and $c(11)>1 thin 000 thin 000$. *It is generation *#{ show math.equation: set text(weight: "bold"); math.bold($11$) };*. Since *#{ show math.equation: set text(weight: "bold"); math.bold($11 times 5=55$) };*, this is after *#{ show math.equation: set text(weight: "bold"); math.bold($55$) };* days.*]]
  #ubu-item(numbering("1)", 2), w: "1)")[$c(15)=10 times 3^(15)=143 thin 489 thin 070$. *This would be more than *#{ show math.equation: set text(weight: "bold"); math.bold($143$) };* million new cases, about twice the population of France.* This is impossible in that country.
  
  At the beginning, everyone an infected person meets can catch the disease. Later, an infected person meets more and more people who have already had it and are therefore protected. They infect fewer than $3$ people. People also change their habits. *The number of cases is no longer multiplied by *#{ show math.equation: set text(weight: "bold"); math.bold($3$) };* in each generation: the model is only good at the beginning.*]
  #ubu-item(numbering("1)", 3), w: "1)")[We go from one term to the next by always multiplying by $0.8$: the sequence $d$ is geometric, with common ratio $0.8$. Its first term is $d(0)=1 thin 000$. So $d(n)=1 thin 000 times 0.8^n$. Its terms are strictly positive and its common ratio is less than $1$: it is decreasing, the epidemic declines.
  
  With a calculator, $d(20) approx 11.5$ and $d(21) approx 9.2$. So $d(20)>10$ and $d(21)<10$. It is generation $21$, and $21 times 5=105$. *There are fewer than *#{ show math.equation: set text(weight: "bold"); math.bold($10$) };* new cases for the first time after *#{ show math.equation: set text(weight: "bold"); math.bold($105$) };* days.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item-bloc([], w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", avant: ((numbering("1)", 4), "1)"),), tete: [We solve:])[#align(center)[#ubu-calcul[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$3(1-x)$], [$<$], [$1$], [],
    [$3-3x$], [$<$], [$1$], [],
    [$2$], [$<$], [$3x$], [],
    [$display(frac(2, 3))$], [$<$], [$x$], []
  )]]
  
  Now $display(frac(2, 3)) approx 0.667$. *The epidemic declines as soon as more than two thirds of the population are protected.* Two thirds is a little less than $67$ %.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [We replace $3$ with $15$:])[#align(center)[#ubu-calcul[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$15(1-x)$], [$<$], [$1$], [],
    [$15-15x$], [$<$], [$1$], [],
    [$14$], [$<$], [$15x$], [],
    [$display(frac(14, 15))$], [$<$], [$x$], []
  )]]
  
  Now $display(frac(14, 15)) approx 0.933$. *For measles, more than *#{ show math.equation: set text(weight: "bold"); math.bold($93.3$) };* % of people must be protected.*
  
  The more contagious the disease, the more people must be protected. Those who are protected also protect those who cannot be: this is herd immunity.]]
]
]



