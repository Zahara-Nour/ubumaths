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

// Exercices (numéros sur carré ambre, sections soulignées en ambre)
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
#block(width: 100%, inset: 0pt, above: 0.5em)[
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
  On prend une feuille de papier de $0","1$ mm d'épaisseur. On la plie en deux, puis encore en deux, et ainsi de suite. On *imagine* que l'on peut continuer autant que l'on veut. On note $u( n )$ l'épaisseur obtenue après $n$ plis, en millimètres. Ainsi, $u( 0 ) = 0","1$.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)", tete: [Les premiers plis.])[#ubu-item(numbering("a)", 1), w: "a)")[Calculer $u( 1 )$, $u( 2 )$ et $u( 3 )$.]
  #ubu-item(numbering("a)", 2), w: "a)")[Quelle est la nature de la suite $u$ ? Donner sa raison et son sens de variation.]
  #ubu-item(numbering("a)", 3), w: "a)")[Exprimer $u( n )$ en fonction de $n$.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 2), w: "1)", tete: [De tête.])[#ubu-item(numbering("a)", 1), w: "a)")[Calculer $2^(10)$. Par combien, à peu près, dix plis multiplient-ils l'épaisseur ?]
  #ubu-item(numbering("a)", 2), w: "a)")[Sans calculatrice, donner un ordre de grandeur de l'épaisseur après $10$ plis, après $20$ plis, puis après $30$ plis. Choisir à chaque fois une unité adaptée.]
  #ubu-item(numbering("a)", 3), w: "a)")[Calculer $u( 20 )$ à la calculatrice, puis convertir en mètres. L'ordre de grandeur était-il bon ?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 3), w: "1)", tete: [Toujours plus haut. Avec la calculatrice ou un tableur, trouver le plus petit nombre de plis pour que l'épaisseur dépasse :])[#ubu-item(numbering("a)", 1), w: "a)")[la hauteur de la tour Eiffel, $330$ m, c'est-à-dire $330 thin 000$ mm ;]
  #ubu-item(numbering("a)", 2), w: "a)")[la hauteur de l'Everest, $8 thin 849$ m ;]
  #ubu-item(numbering("a)", 3), w: "a)")[la distance de la Terre à la Lune, $384 thin 400$ km, c'est-à-dire $3","844 times 10^(11)$ mm.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 4), w: "1)", tete: [Et en vrai ? Une feuille A4 mesure $21$ cm sur $29","7$ cm. Son aire est donc $623","7$ cm². On note $v( n )$ l'aire de la feuille pliée $n$ fois, en cm². Ainsi, $v( 0 ) = 623","7$.])[#ubu-item(numbering("a)", 1), w: "a)")[Quelle est la nature de la suite $v$ ? Donner son sens de variation, puis exprimer $v( n )$ en fonction de $n$.]
  #ubu-item(numbering("a)", 2), w: "a)")[Calculer l'aire et l'épaisseur de la feuille pliée $7$ fois, puis $10$ fois.]
  #ubu-item(numbering("a)", 3), w: "a)")[Pourquoi ne peut-on pas plier une vraie feuille autant de fois que l'on veut ?]]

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
#block(width: 100%, inset: 0pt, above: 0.5em)[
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
  On prend une feuille de papier de $0","1$ mm d'épaisseur. On la plie en deux, puis encore en deux, et ainsi de suite. On *imagine* que l'on peut continuer autant que l'on veut. On note $u( n )$ l'épaisseur obtenue après $n$ plis, en millimètres.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)")[Quelle est la nature de la suite $u$ ? Exprimer $u( n )$ en fonction de $n$.]
  #ubu-item(numbering("1)", 2), w: "1)")[Sans calculatrice, donner un ordre de grandeur de l'épaisseur après $10$ plis, puis après $20$ plis. On pourra commencer par calculer $2^(10)$.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 3), w: "1)", tete: [Avec la calculatrice ou un tableur, trouver le plus petit nombre de plis pour que l'épaisseur dépasse :])[#ubu-item(numbering("a)", 1), w: "a)")[la hauteur de l'Everest, $8 thin 849$ m ;]
  #ubu-item(numbering("a)", 2), w: "a)")[la distance de la Terre à la Lune, $384 thin 400$ km. On rappelle que $1$ km est égal à $10^6$ mm.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 4), w: "1)", tete: [Et en vrai ? Une feuille A4 mesure $21$ cm sur $29","7$ cm. On note $v( n )$ l'aire de la feuille pliée $n$ fois, en cm².])[#ubu-item(numbering("a)", 1), w: "a)")[Exprimer $v( n )$ en fonction de $n$.]
  #ubu-item(numbering("a)", 2), w: "a)")[Calculer l'aire et l'épaisseur de la feuille pliée $10$ fois. Que peut-on en conclure ?]]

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
#block(width: 100%, inset: 0pt, above: 0.5em)[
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
  Voici une devinette connue. Un nénuphar pousse sur un lac. Chaque jour, sa surface double. À la fin du 30e jour, il couvre tout le lac.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)", tete: [La devinette.])[#ubu-item(numbering("a)", 1), w: "a)")[À la fin de quel jour le nénuphar couvre-t-il la moitié du lac ?]
  #ubu-item(numbering("a)", 2), w: "a)")[À la fin de quel jour en couvre-t-il le quart ?]
  #ubu-item(numbering("a)", 3), w: "a)")[Un autre nénuphar part de presque rien et grandit chaque jour de la *même surface*. Il couvre lui aussi tout le lac en $30$ jours. Quel jour en couvre-t-il la moitié ? Quelle erreur risque-t-on de faire à la question a) ?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 2), w: "1)", tete: [Remonter le temps. On note $v( k )$ la part du lac couverte $k$ jours *avant* la fin du 30e jour. Ainsi, $v( 0 ) = 1$.])[#ubu-item(numbering("a)", 1), w: "a)")[Quelle est la nature de la suite $v$ ? Exprimer $v( k )$ en fonction de $k$.]
  #ubu-item(numbering("a)", 2), w: "a)")[Quelle part du lac est couverte à la fin du 25e jour ? Donner une fraction, puis un pourcentage arrondi au dixième.]
  #ubu-item(numbering("a)", 3), w: "a)")[À la calculatrice, trouver le plus petit entier $k$ tel que $v( k )$ soit inférieur à $1$ %. De quel jour s'agit-il ? Interpréter.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 3), w: "1)", tete: [Changer le départ ou le lac.])[#ubu-item(numbering("a)", 1), w: "a)")[Au départ, on met *deux* nénuphars identiques au premier. À la fin de quel jour le lac est-il couvert ?]
  #ubu-item(numbering("a)", 2), w: "a)")[On garde un seul nénuphar, mais le lac est deux fois plus grand. À la fin de quel jour le lac est-il couvert ?]
  #ubu-item(numbering("a)", 3), w: "a)")[Et si le lac est $1 thin 000$ fois plus grand ?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 4), w: "1)", tete: [Réagir. On revient au premier lac, avec un seul nénuphar.])[#ubu-item(numbering("a)", 1), w: "a)")[À la fin du 28e jour, on arrache les trois quarts du nénuphar. Le reste continue à doubler chaque jour. À la fin de quel jour le lac est-il couvert ? Combien de jours a-t-on gagnés ?]
  #ubu-item(numbering("a)", 2), w: "a)")[On essaie autre chose : chaque soir, après le doublement, on arrache $40$ % de la surface. Par combien la surface est-elle multipliée d'un soir à l'autre ? Que devient le nénuphar ?]
  #ubu-item(numbering("a)", 3), w: "a)")[Même question si l'on arrache $60$ % chaque soir. Quel pourcentage faut-il arracher pour que la surface reste stable ?]]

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
#block(width: 100%, inset: 0pt, above: 0.5em)[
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
  Voici une devinette connue. Un nénuphar pousse sur un lac. Chaque jour, sa surface double. À la fin du 30e jour, il couvre tout le lac.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)")[À la fin de quel jour le nénuphar couvre-t-il la moitié du lac ? Expliquer.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 2), w: "1)", tete: [On note $v( k )$ la part du lac couverte $k$ jours *avant* la fin du 30e jour. Ainsi, $v( 0 ) = 1$.])[#ubu-item(numbering("a)", 1), w: "a)")[Quelle est la nature de la suite $v$ ? Exprimer $v( k )$ en fonction de $k$.]
  #ubu-item(numbering("a)", 2), w: "a)")[On observe le lac à la fin de chaque jour. Quel jour le nénuphar couvre-t-il plus de $1$ % du lac pour la première fois ? Interpréter.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 3), w: "1)", tete: [À la fin de quel jour le lac est-il couvert :])[#ubu-item(numbering("a)", 1), w: "a)")[si l'on met au départ deux nénuphars identiques au premier ?]
  #ubu-item(numbering("a)", 2), w: "a)")[si l'on garde un seul nénuphar, mais que le lac est $1 thin 000$ fois plus grand ?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 4), w: "1)", tete: [Pour freiner le nénuphar, on arrache chaque soir une partie de sa surface, après le doublement.])[#ubu-item(numbering("a)", 1), w: "a)")[On arrache $40$ % de la surface chaque soir. Que devient le nénuphar ?]
  #ubu-item(numbering("a)", 2), w: "a)")[Même question avec $60$ %.]
  #ubu-item(numbering("a)", 3), w: "a)")[Quel pourcentage faut-il arracher pour que la surface reste stable ?]]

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
#block(width: 100%, inset: 0pt, above: 0.5em)[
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
  Chaque personne a $2$ parents biologiques. Chacun d'eux a aussi $2$ parents biologiques, et ainsi de suite. On note $u( n )$ le nombre d'ancêtres d'une personne à la $n$-ième génération avant elle : ses parents sont la génération $1$, ses grands-parents la génération $2$. Ainsi, $u( 1 ) = 2$. On compte $25$ ans par génération.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)", tete: [L'arbre.])[#ubu-item(numbering("a)", 1), w: "a)")[Calculer $u( 2 )$, $u( 3 )$ et $u( 4 )$.]
  #ubu-item(numbering("a)", 2), w: "a)")[Quelle est la nature de la suite $u$ ? Montrer que $u(n)=2^n$.]
  #ubu-item(numbering("a)", 3), w: "a)")[Calculer $u( 10 )$. Il y a combien d'années environ vivaient ces ancêtres ?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 2), w: "1)", tete: [Il y a mille ans.])[#ubu-item(numbering("a)", 1), w: "a)")[Combien de générations y a-t-il en $1 thin 000$ ans ?]
  #ubu-item(numbering("a)", 2), w: "a)")[Sans calculatrice, donner un ordre de grandeur du nombre d'ancêtres à cette génération. On pourra utiliser $2^(10) approx 10^3$.]
  #ubu-item(numbering("a)", 3), w: "a)")[Il y a mille ans, la Terre comptait environ $300$ millions d'habitants (c'est une estimation). Comparer. Que peut-on en penser ?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 3), w: "1)", tete: [Où cela coince-t-il ?])[#ubu-item(numbering("a)", 1), w: "a)")[À la calculatrice, trouver la première génération pour laquelle $u( n )$ dépasse $300$ millions.]
  #ubu-item(numbering("a)", 2), w: "a)")[À combien d'années avant nous cela correspond-il ?]
  #ubu-item(numbering("a)", 3), w: "a)")[On compte maintenant $30$ ans par génération. Combien de générations complètes y a-t-il en $1 thin 000$ ans ? Le problème disparaît-il ?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 4), w: "1)", tete: [L'explication. Sur la figure, les parents de la personne sont cousins germains : ils ont deux grands-parents en commun, le couple en orange.])[#import "@preview/cetz:0.3.0"
  
  #align(center)[
  #cetz.canvas({
    import cetz.draw: *
    scale(x: 0.5205, y: 0.5205)
    rect((-9, -0.6), (5.6, 5.4), stroke: none)
    content((-9, 5.4), anchor: "north-west", box(width: 7.599cm, height: 3.123cm, clip: true, place(top + left, dx: -1cm, dy: -1cm, cetz.canvas({
      import cetz.draw: *
      scale(x: 0.5205, y: 0.5205)
      rect((-10.921, -2.521), (7.521, 7.321), stroke: none)
      // element seg_3
      line((0, 0), (-2.7, 1.6), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_6
      line((0, 0), (2.7, 1.6), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_9
      line((-2.7, 1.6), (-4, 3.2), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_12
      line((-2.7, 1.6), (-1.4, 3.2), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_15
      line((2.7, 1.6), (1.4, 3.2), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_18
      line((2.7, 1.6), (4, 3.2), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_21
      line((-4, 3.2), (-5, 4.8), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_24
      line((-4, 3.2), (-3, 4.8), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_27
      line((-1.4, 3.2), (-1, 4.8), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_30
      line((-1.4, 3.2), (1, 4.8), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_33
      line((1.4, 3.2), (-1, 4.8), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_36
      line((1.4, 3.2), (1, 4.8), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_39
      line((4, 3.2), (3, 4.8), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_42
      line((4, 3.2), (5, 4.8), stroke: rgb("#6c727e") + 1.5pt)
      // element pt_43
      circle((0, 0), radius: 0.154, fill: rgb("#2563eb"), stroke: none)
      // element pt_44
      circle((-2.7, 1.6), radius: 0.154, fill: rgb("#2563eb"), stroke: none)
      // element pt_45
      circle((2.7, 1.6), radius: 0.154, fill: rgb("#2563eb"), stroke: none)
      // element pt_46
      circle((-4, 3.2), radius: 0.154, fill: rgb("#2563eb"), stroke: none)
      // element pt_47
      circle((-1.4, 3.2), radius: 0.154, fill: rgb("#2563eb"), stroke: none)
      // element pt_48
      circle((1.4, 3.2), radius: 0.154, fill: rgb("#2563eb"), stroke: none)
      // element pt_49
      circle((4, 3.2), radius: 0.154, fill: rgb("#2563eb"), stroke: none)
      // element pt_50
      circle((-5, 4.8), radius: 0.154, fill: rgb("#2563eb"), stroke: none)
      // element pt_51
      circle((-3, 4.8), radius: 0.154, fill: rgb("#2563eb"), stroke: none)
      // element pt_52
      circle((-1, 4.8), radius: 0.154, fill: rgb("#b65a00"), stroke: none)
      // element pt_53
      circle((1, 4.8), radius: 0.154, fill: rgb("#b65a00"), stroke: none)
      // element pt_54
      circle((3, 4.8), radius: 0.154, fill: rgb("#2563eb"), stroke: none)
      // element pt_55
      circle((5, 4.8), radius: 0.154, fill: rgb("#2563eb"), stroke: none)
      // element txt_56
      // element txt_57
      // element txt_58
      // element txt_59
    }))))
    content((-7.4, 0), text(size: 9pt, fill: rgb("#000000"), "la personne"))
    content((-7.4, 1.6), text(size: 9pt, fill: rgb("#000000"), "génération 1"))
    content((-7.4, 3.2), text(size: 9pt, fill: rgb("#000000"), "génération 2"))
    content((-7.4, 4.8), text(size: 9pt, fill: rgb("#000000"), "génération 3"))
  })
  ]
  
  #ubu-item(numbering("a)", 1), w: "a)")[Compter sur la figure les parents, les grands-parents et les arrière-grands-parents de cette personne. Comparer avec $u( 1 )$, $u( 2 )$ et $u( 3 )$.]
  #ubu-item(numbering("a)", 2), w: "a)")[À la génération $4$, combien cette personne a-t-elle d'ancêtres différents, si personne d'autre n'apparaît deux fois ? Comparer avec $u( 4 )$.]
  #ubu-item(numbering("a)", 3), w: "a)")[Que compte en réalité $u( n )$ ? Expliquer le résultat de la question 2).]]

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
#block(width: 100%, inset: 0pt, above: 0.5em)[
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
  Chaque personne a $2$ parents biologiques. Chacun d'eux a aussi $2$ parents biologiques, et ainsi de suite. On note $u( n )$ le nombre d'ancêtres d'une personne à la $n$-ième génération avant elle : ses parents sont la génération $1$, ses grands-parents la génération $2$. On compte $25$ ans par génération.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)")[Quelle est la nature de la suite $u$ ? Exprimer $u( n )$ en fonction de $n$.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 2), w: "1)", tete: [Il y a mille ans, la Terre comptait environ $300$ millions d'habitants (c'est une estimation).])[#ubu-item(numbering("a)", 1), w: "a)")[Selon la formule, combien d'ancêtres une personne avait-elle il y a $1 thin 000$ ans ? Comparer avec la population de la Terre.]
  #ubu-item(numbering("a)", 2), w: "a)")[À la calculatrice, trouver la première génération pour laquelle $u( n )$ dépasse $300$ millions. À combien d'années avant nous cela correspond-il ?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 3), w: "1)", tete: [Sur la figure, les parents de la personne sont cousins germains : ils ont deux grands-parents en commun, le couple en orange.])[#import "@preview/cetz:0.3.0"
  
  #align(center)[
  #cetz.canvas({
    import cetz.draw: *
    scale(x: 0.5205, y: 0.5205)
    rect((-9, -0.6), (5.6, 5.4), stroke: none)
    content((-9, 5.4), anchor: "north-west", box(width: 7.599cm, height: 3.123cm, clip: true, place(top + left, dx: -1cm, dy: -1cm, cetz.canvas({
      import cetz.draw: *
      scale(x: 0.5205, y: 0.5205)
      rect((-10.921, -2.521), (7.521, 7.321), stroke: none)
      // element seg_3
      line((0, 0), (-2.7, 1.6), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_6
      line((0, 0), (2.7, 1.6), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_9
      line((-2.7, 1.6), (-4, 3.2), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_12
      line((-2.7, 1.6), (-1.4, 3.2), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_15
      line((2.7, 1.6), (1.4, 3.2), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_18
      line((2.7, 1.6), (4, 3.2), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_21
      line((-4, 3.2), (-5, 4.8), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_24
      line((-4, 3.2), (-3, 4.8), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_27
      line((-1.4, 3.2), (-1, 4.8), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_30
      line((-1.4, 3.2), (1, 4.8), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_33
      line((1.4, 3.2), (-1, 4.8), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_36
      line((1.4, 3.2), (1, 4.8), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_39
      line((4, 3.2), (3, 4.8), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_42
      line((4, 3.2), (5, 4.8), stroke: rgb("#6c727e") + 1.5pt)
      // element pt_43
      circle((0, 0), radius: 0.154, fill: rgb("#2563eb"), stroke: none)
      // element pt_44
      circle((-2.7, 1.6), radius: 0.154, fill: rgb("#2563eb"), stroke: none)
      // element pt_45
      circle((2.7, 1.6), radius: 0.154, fill: rgb("#2563eb"), stroke: none)
      // element pt_46
      circle((-4, 3.2), radius: 0.154, fill: rgb("#2563eb"), stroke: none)
      // element pt_47
      circle((-1.4, 3.2), radius: 0.154, fill: rgb("#2563eb"), stroke: none)
      // element pt_48
      circle((1.4, 3.2), radius: 0.154, fill: rgb("#2563eb"), stroke: none)
      // element pt_49
      circle((4, 3.2), radius: 0.154, fill: rgb("#2563eb"), stroke: none)
      // element pt_50
      circle((-5, 4.8), radius: 0.154, fill: rgb("#2563eb"), stroke: none)
      // element pt_51
      circle((-3, 4.8), radius: 0.154, fill: rgb("#2563eb"), stroke: none)
      // element pt_52
      circle((-1, 4.8), radius: 0.154, fill: rgb("#b65a00"), stroke: none)
      // element pt_53
      circle((1, 4.8), radius: 0.154, fill: rgb("#b65a00"), stroke: none)
      // element pt_54
      circle((3, 4.8), radius: 0.154, fill: rgb("#2563eb"), stroke: none)
      // element pt_55
      circle((5, 4.8), radius: 0.154, fill: rgb("#2563eb"), stroke: none)
      // element txt_56
      // element txt_57
      // element txt_58
      // element txt_59
    }))))
    content((-7.4, 0), text(size: 9pt, fill: rgb("#000000"), "la personne"))
    content((-7.4, 1.6), text(size: 9pt, fill: rgb("#000000"), "génération 1"))
    content((-7.4, 3.2), text(size: 9pt, fill: rgb("#000000"), "génération 2"))
    content((-7.4, 4.8), text(size: 9pt, fill: rgb("#000000"), "génération 3"))
  })
  ]
  
  #ubu-item(numbering("a)", 1), w: "a)")[Combien d'arrière-grands-parents différents cette personne a-t-elle ? Comparer avec $u( 3 )$.]
  #ubu-item(numbering("a)", 2), w: "a)")[À la génération $4$, combien a-t-elle d'ancêtres différents, si personne d'autre n'apparaît deux fois ? Comparer avec $u( 4 )$.]]
  #ubu-item(numbering("1)", 4), w: "1)")[Que compte en réalité $u( n )$ ? Expliquer le résultat de la question 2).]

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
#block(width: 100%, inset: 0pt, above: 0.5em)[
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
  À Boston, en 1920, Charles Ponzi promet à ses clients $50$ % de gain en $45$ jours. En réalité, il ne place presque rien : il paie les premiers clients avec l'argent des suivants. Ce genre de système est interdit.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Voici un modèle *imaginaire*. Chaque client verse $1 thin 000$ € une seule fois, et reçoit $1 thin 500$ € un mois plus tard. L'escroc paie les clients d'un mois avec l'argent des nouveaux clients du mois suivant, exactement. On note $p( n )$ le nombre de nouveaux clients du mois $n$. Au mois $0$, il y a $160$ clients : $p( 0 ) = 160$.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)", tete: [Le mécanisme.])[#ubu-item(numbering("a)", 1), w: "a)")[Combien d'argent l'escroc reçoit-il au mois $0$ ? Combien doit-il rendre un mois plus tard ?]
  #ubu-item(numbering("a)", 2), w: "a)")[Combien de nouveaux clients lui faut-il au mois $1$ ?]
  #ubu-item(numbering("a)", 3), w: "a)")[Calculer de même $p( 2 )$ et $p( 3 )$.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 2), w: "1)", tete: [Une suite.])[#ubu-item(numbering("a)", 1), w: "a)")[Expliquer pourquoi $1 thin 000 times p(n+1)=1 thin 500 times p(n)$. Quelle est la nature de la suite $p$ ?]
  #ubu-item(numbering("a)", 2), w: "a)")[Exprimer $p( n )$ en fonction de $n$.]
  #ubu-item(numbering("a)", 3), w: "a)")[Combien de nouveaux clients faut-il pour le seul mois $12$ ?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 3), w: "1)", tete: [Jusqu'où ? Utiliser la calculatrice ou un tableur.])[#ubu-item(numbering("a)", 1), w: "a)")[Quel est le premier mois où il faut au moins $100 thin 000$ nouveaux clients, la population d'une grande ville ?]
  #ubu-item(numbering("a)", 2), w: "a)")[Quel est le premier mois où il en faut au moins $8$ milliards, à peu près la population mondiale ?]
  #ubu-item(numbering("a)", 3), w: "a)")[Le système finit par s'effondrer. Est-ce une malchance ?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 4), w: "1)", tete: [Qui gagne, qui perd ? On suppose que personne ne vient au mois $6$.])[#ubu-item(numbering("a)", 1), w: "a)")[Quels clients ne sont jamais payés ? Combien sont-ils, et combien perdent-ils en tout ?]
  #ubu-item(numbering("a)", 2), w: "a)")[Combien de clients ont été payés ? Combien ont-ils gagné en tout ?]
  #ubu-item(numbering("a)", 3), w: "a)")[Comparer la perte totale et le gain total. Où est passée la différence ?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 5), w: "1)", tete: [Une promesse plus sage ? Un autre escroc promet seulement $10$ % de gain en un mois. Il commence lui aussi avec $160$ clients. On note $q( n )$ le nombre de nouveaux clients du mois $n$.])[#ubu-item(numbering("a)", 1), w: "a)")[Justifier que $q(n)=160 times 1","1^n$.]
  #ubu-item(numbering("a)", 2), w: "a)")[Quel est le premier mois où il faut au moins $100 thin 000$ nouveaux clients ?]
  #ubu-item(numbering("a)", 3), w: "a)")[Par rapport au premier escroc, qu'est-ce qui change ? Qu'est-ce qui ne change pas ?]]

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
#block(width: 100%, inset: 0pt, above: 0.5em)[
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
  À Boston, en 1920, Charles Ponzi promet à ses clients $50$ % de gain en $45$ jours. En réalité, il ne place presque rien : il paie les premiers clients avec l'argent des suivants. Ce genre de système est interdit.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Voici un modèle *imaginaire*. Chaque client verse $1 thin 000$ € une seule fois, et reçoit $1 thin 500$ € un mois plus tard. L'escroc paie les clients d'un mois avec l'argent des nouveaux clients du mois suivant, exactement. On note $p( n )$ le nombre de nouveaux clients du mois $n$. Au mois $0$, il y a $160$ clients : $p( 0 ) = 160$.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)")[Montrer que la suite $p$ est géométrique. Donner sa raison, puis exprimer $p( n )$ en fonction de $n$.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 2), w: "1)", tete: [Avec la calculatrice ou un tableur, trouver le premier mois où il faut :])[#ubu-item(numbering("a)", 1), w: "a)")[au moins $100 thin 000$ nouveaux clients, la population d'une grande ville ;]
  #ubu-item(numbering("a)", 2), w: "a)")[au moins $8$ milliards de nouveaux clients, à peu près la population mondiale. Que peut-on en conclure ?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 3), w: "1)", tete: [On suppose que personne ne vient au mois $6$.])[#ubu-item(numbering("a)", 1), w: "a)")[Combien de clients perdent leur argent ? Combien perdent-ils en tout ?]
  #ubu-item(numbering("a)", 2), w: "a)")[Combien les autres clients ont-ils gagné en tout ? Où est passée la différence ?]]
  #ubu-item(numbering("1)", 4), w: "1)")[Un autre escroc promet seulement $10$ % de gain en un mois. Il commence lui aussi avec $160$ clients. On note $q( n )$ le nombre de nouveaux clients du mois $n$. Exprimer $q( n )$ en fonction de $n$, puis trouver le premier mois où il faut au moins $100 thin 000$ nouveaux clients. Ce système est-il plus solide ?]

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
#block(width: 100%, inset: 0pt, above: 0.5em)[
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
  En 1798, l'économiste anglais Thomas Malthus écrit que, si rien ne la freine, une population double tous les $25$ ans. La nourriture produite, elle, n'augmente que d'une même quantité tous les $25$ ans.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  On compte par périodes de $25$ ans. Au départ, la population vaut $1$ et la nourriture vaut $1$ : elle suffit juste à nourrir tout le monde. À chaque période, la population double et la nourriture augmente de $1$. Après $n$ périodes, on note $p( n )$ la population et $r( n )$ la nourriture : il y a assez à manger pour $r( n )$ unités de population.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)", tete: [Deux suites.])[#ubu-item(numbering("a)", 1), w: "a)")[Calculer $p( n )$ et $r( n )$ pour $n$ allant de $0$ à $4$.]
  #ubu-item(numbering("a)", 2), w: "a)")[Quelle est la nature de chaque suite ? Exprimer $p( n )$ et $r( n )$ en fonction de $n$.]
  #ubu-item(numbering("a)", 3), w: "a)")[Dans un même repère, représenter les deux suites pour $n$ allant de $0$ à $5$. Que remarque-t-on ?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 2), w: "1)", tete: [La part de chacun. La part de nourriture de chaque personne est $display(frac(r(n), p(n)))$. Au départ, elle vaut $1$.])[#ubu-item(numbering("a)", 1), w: "a)")[Calculer cette part pour $n = 1$, $n = 2$ et $n = 4$.]
  #ubu-item(numbering("a)", 2), w: "a)")[Calculer la population, la nourriture et la part de chacun au bout de $200$ ans. Interpréter.]
  #ubu-item(numbering("a)", 3), w: "a)")[Comparer la population et la nourriture au bout de $300$ ans.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 3), w: "1)", tete: [Un pays *imaginaire*. Il compte $10$ millions d'habitants, et sa population augmente de $3$ % par an. Il produit de quoi nourrir $15$ millions de personnes, et chaque année de quoi nourrir $0","6$ million de personnes de plus. Après $n$ années, on note $a( n )$ la population et $b( n )$ le nombre de personnes que l'on peut nourrir, en millions.])[#ubu-item(numbering("a)", 1), w: "a)")[Justifier que $a(n)=10 times 1","03^n$ et que $b( n ) = 15 + 0","6 n$.]
  #ubu-item(numbering("a)", 2), w: "a)")[Avec un tableur ou la calculatrice, remplir un tableau de valeurs de $a( n )$ et de $b( n )$. Comment l'écart entre les deux évolue-t-il ? Au bout de combien d'années la nourriture manque-t-elle pour la première fois ?]
  #ubu-item(numbering("a)", 3), w: "a)")[On double la nourriture de départ : $30$ millions au lieu de $15$, avec la même augmentation chaque année. Combien d'années de répit cela donne-t-il ?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 4), w: "1)", tete: [Et en réalité ? La Terre comptait environ $1$ milliard d'habitants en $1800$ et $8$ milliards en $2022$.])[#ubu-item(numbering("a)", 1), w: "a)")[Si la population avait doublé tous les $25$ ans depuis $1800$, combien y aurait-il d'habitants en $2025$ ?]
  #ubu-item(numbering("a)", 2), w: "a)")[Pour passer de $1$ à $8$ milliards, combien de fois la population a-t-elle doublé ? Cela fait un doublement tous les combien d'années, en moyenne ?]
  #ubu-item(numbering("a)", 3), w: "a)")[Donner deux raisons pour lesquelles le modèle de Malthus n'a pas décrit la suite.]]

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
#block(width: 100%, inset: 0pt, above: 0.5em)[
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
  En 1798, l'économiste anglais Thomas Malthus écrit que, si rien ne la freine, une population double tous les $25$ ans. La nourriture produite, elle, n'augmente que d'une même quantité tous les $25$ ans.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  On compte par périodes de $25$ ans. Au départ, la population vaut $1$ et la nourriture vaut $1$ : elle suffit juste à nourrir tout le monde. À chaque période, la population double et la nourriture augmente de $1$. Après $n$ périodes, on note $p( n )$ la population et $r( n )$ la nourriture : il y a assez à manger pour $r( n )$ unités de population.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)")[Quelle est la nature de chaque suite ? Exprimer $p( n )$ et $r( n )$ en fonction de $n$.]
  #ubu-item(numbering("1)", 2), w: "1)")[La part de nourriture de chaque personne est $display(frac(r(n), p(n)))$. Au départ, elle vaut $1$. Calculer cette part au bout de $200$ ans et interpréter.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 3), w: "1)", tete: [Un pays *imaginaire* compte $10$ millions d'habitants, et sa population augmente de $3$ % par an. Il produit de quoi nourrir $15$ millions de personnes, et chaque année de quoi nourrir $0","6$ million de personnes de plus. Après $n$ années, on note $a( n )$ la population et $b( n )$ le nombre de personnes que l'on peut nourrir, en millions.])[#ubu-item(numbering("a)", 1), w: "a)")[Exprimer $a( n )$ et $b( n )$ en fonction de $n$.]
  #ubu-item(numbering("a)", 2), w: "a)")[Avec un tableur ou la calculatrice, trouver au bout de combien d'années la nourriture manque pour la première fois.]
  #ubu-item(numbering("a)", 3), w: "a)")[On double la nourriture de départ : $30$ millions au lieu de $15$, avec la même augmentation chaque année. Combien d'années de répit cela donne-t-il ?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 4), w: "1)", tete: [La Terre comptait environ $1$ milliard d'habitants en $1800$ et $8$ milliards en $2022$.])[#ubu-item(numbering("a)", 1), w: "a)")[Si la population avait doublé tous les $25$ ans depuis $1800$, combien y aurait-il d'habitants en $2025$ ?]
  #ubu-item(numbering("a)", 2), w: "a)")[Donner deux raisons pour lesquelles le modèle de Malthus n'a pas décrit la suite.]]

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
#block(width: 100%, inset: 0pt, above: 0.5em)[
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
  Au début d'une épidémie, personne n'est protégé. Le nombre $R_0$ est le nombre moyen de personnes qu'un malade contamine. On étudie une maladie *imaginaire* pour laquelle $R_0=3$. Il y a $10$ premiers malades : c'est la génération $0$. Les malades d'une génération contaminent la suivante en $5$ jours. On note $c( n )$ le nombre de nouveaux malades de la génération $n$. Ainsi, $c( 0 ) = 10$.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  La figure montre les deux premières générations issues d'un seul malade.
  ]
  
  #import "@preview/cetz:0.3.0"
  
  #align(center)[
  #cetz.canvas({
    import cetz.draw: *
    scale(x: 0.5804, y: 0.5804)
    rect((-1.6, -5.2), (9.6, 4.2), stroke: none)
    content((-1.6, 4.2), anchor: "north-west", box(width: 6.5cm, height: 5.456cm, clip: true, place(top + left, dx: -1cm, dy: -1cm, cetz.canvas({
      import cetz.draw: *
      scale(x: 0.5804, y: 0.5804)
      rect((-3.323, -6.923), (11.323, 5.923), stroke: none)
      // element seg_3
      line((0, 0), (4, 2.7), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_6
      line((0, 0), (4, 0), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_9
      line((0, 0), (4, -2.7), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_12
      line((4, 2.7), (8, 3.6), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_15
      line((4, 2.7), (8, 2.7), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_18
      line((4, 2.7), (8, 1.8), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_21
      line((4, 0), (8, 0.9), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_24
      line((4, 0), (8, 0), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_27
      line((4, 0), (8, -0.9), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_30
      line((4, -2.7), (8, -1.8), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_33
      line((4, -2.7), (8, -2.7), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_36
      line((4, -2.7), (8, -3.6), stroke: rgb("#6c727e") + 1.5pt)
      // element pt_37
      circle((0, 0), radius: 0.138, fill: rgb("#dc2626"), stroke: none)
      // element pt_38
      circle((4, 2.7), radius: 0.138, fill: rgb("#b65a00"), stroke: none)
      // element pt_39
      circle((4, 0), radius: 0.138, fill: rgb("#b65a00"), stroke: none)
      // element pt_40
      circle((4, -2.7), radius: 0.138, fill: rgb("#b65a00"), stroke: none)
      // element pt_41
      circle((8, 3.6), radius: 0.138, fill: rgb("#2563eb"), stroke: none)
      // element pt_42
      circle((8, 2.7), radius: 0.138, fill: rgb("#2563eb"), stroke: none)
      // element pt_43
      circle((8, 1.8), radius: 0.138, fill: rgb("#2563eb"), stroke: none)
      // element pt_44
      circle((8, 0.9), radius: 0.138, fill: rgb("#2563eb"), stroke: none)
      // element pt_45
      circle((8, 0), radius: 0.138, fill: rgb("#2563eb"), stroke: none)
      // element pt_46
      circle((8, -0.9), radius: 0.138, fill: rgb("#2563eb"), stroke: none)
      // element pt_47
      circle((8, -1.8), radius: 0.138, fill: rgb("#2563eb"), stroke: none)
      // element pt_48
      circle((8, -2.7), radius: 0.138, fill: rgb("#2563eb"), stroke: none)
      // element pt_49
      circle((8, -3.6), radius: 0.138, fill: rgb("#2563eb"), stroke: none)
      // element txt_50
      // element txt_51
      // element txt_52
    }))))
    content((0, -4.6), text(size: 9pt, fill: rgb("#000000"), "génération 0"))
    content((4, -4.6), text(size: 9pt, fill: rgb("#000000"), "génération 1"))
    content((8, -4.6), text(size: 9pt, fill: rgb("#000000"), "génération 2"))
  })
  ]
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 1), w: "1)", tete: [Le démarrage.])[#ubu-item(numbering("a)", 1), w: "a)")[Calculer $c( 1 )$, $c( 2 )$ et $c( 3 )$.]
  #ubu-item(numbering("a)", 2), w: "a)")[Quelle est la nature de la suite $c$ ? Exprimer $c( n )$ en fonction de $n$.]
  #ubu-item(numbering("a)", 3), w: "a)")[Combien y a-t-il de nouveaux malades au bout de $30$ jours ?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 2), w: "1)", tete: [Un modèle pour le début seulement.])[#ubu-item(numbering("a)", 1), w: "a)")[À la calculatrice, trouver la première génération qui compte au moins un million de nouveaux malades. Au bout de combien de jours est-ce ?]
  #ubu-item(numbering("a)", 2), w: "a)")[Calculer $c( 15 )$. Comparer avec la population de la France, environ $69$ millions d'habitants.]
  #ubu-item(numbering("a)", 3), w: "a)")[Pourquoi ce modèle cesse-t-il d'être vrai au bout d'un certain temps ?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 3), w: "1)", tete: [Le seuil $1$. Après des mesures, chaque malade ne contamine plus que $0","8$ personne en moyenne. Il y a alors $1 thin 000$ malades. On note $d( n )$ le nombre de nouveaux malades, $n$ générations plus tard. Ainsi, $d(0)=1 thin 000$.])[#ubu-item(numbering("a)", 1), w: "a)")[Que signifie ce nombre $0","8$ ? Répondre en imaginant un groupe de $10$ malades.]
  #ubu-item(numbering("a)", 2), w: "a)")[Exprimer $d( n )$ en fonction de $n$. Quel est le sens de variation de la suite $d$ ? Que se passerait-il si chaque malade contaminait exactement $1$ personne ?]
  #ubu-item(numbering("a)", 3), w: "a)")[À la calculatrice, trouver la première génération qui compte moins de $10$ nouveaux malades. Au bout de combien de jours est-ce ?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 4), w: "1)", tete: [Se protéger tous ensemble. Une part $x$ de la population est protégée : ces personnes sont vaccinées ou déjà guéries. On suppose que leur protection est totale. Un malade ne contamine plus alors, en moyenne, que $R_0 times (1-x)$ personnes.])[#ubu-item(numbering("a)", 1), w: "a)")[Avec $R_0=3$, calculer ce nombre pour $50$ % de personnes protégées, puis pour $70$ %. L'épidémie recule-t-elle ?]
  #ubu-item(numbering("a)", 2), w: "a)")[À partir de quelle part de personnes protégées l'épidémie recule-t-elle ?]
  #ubu-item(numbering("a)", 3), w: "a)")[Pour la rougeole, $R_0$ est proche de $15$. Répondre à la même question. Que remarque-t-on ?]]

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
#block(width: 100%, inset: 0pt, above: 0.5em)[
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
  Au début d'une épidémie, personne n'est protégé. Le nombre $R_0$ est le nombre moyen de personnes qu'un malade contamine. On étudie une maladie *imaginaire* pour laquelle $R_0=3$. Il y a $10$ premiers malades : c'est la génération $0$. Les malades d'une génération contaminent la suivante en $5$ jours. On note $c( n )$ le nombre de nouveaux malades de la génération $n$. Ainsi, $c( 0 ) = 10$.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  La figure montre les deux premières générations issues d'un seul malade.
  ]
  
  #import "@preview/cetz:0.3.0"
  
  #align(center)[
  #cetz.canvas({
    import cetz.draw: *
    scale(x: 0.5804, y: 0.5804)
    rect((-1.6, -5.2), (9.6, 4.2), stroke: none)
    content((-1.6, 4.2), anchor: "north-west", box(width: 6.5cm, height: 5.456cm, clip: true, place(top + left, dx: -1cm, dy: -1cm, cetz.canvas({
      import cetz.draw: *
      scale(x: 0.5804, y: 0.5804)
      rect((-3.323, -6.923), (11.323, 5.923), stroke: none)
      // element seg_3
      line((0, 0), (4, 2.7), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_6
      line((0, 0), (4, 0), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_9
      line((0, 0), (4, -2.7), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_12
      line((4, 2.7), (8, 3.6), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_15
      line((4, 2.7), (8, 2.7), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_18
      line((4, 2.7), (8, 1.8), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_21
      line((4, 0), (8, 0.9), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_24
      line((4, 0), (8, 0), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_27
      line((4, 0), (8, -0.9), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_30
      line((4, -2.7), (8, -1.8), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_33
      line((4, -2.7), (8, -2.7), stroke: rgb("#6c727e") + 1.5pt)
      // element seg_36
      line((4, -2.7), (8, -3.6), stroke: rgb("#6c727e") + 1.5pt)
      // element pt_37
      circle((0, 0), radius: 0.138, fill: rgb("#dc2626"), stroke: none)
      // element pt_38
      circle((4, 2.7), radius: 0.138, fill: rgb("#b65a00"), stroke: none)
      // element pt_39
      circle((4, 0), radius: 0.138, fill: rgb("#b65a00"), stroke: none)
      // element pt_40
      circle((4, -2.7), radius: 0.138, fill: rgb("#b65a00"), stroke: none)
      // element pt_41
      circle((8, 3.6), radius: 0.138, fill: rgb("#2563eb"), stroke: none)
      // element pt_42
      circle((8, 2.7), radius: 0.138, fill: rgb("#2563eb"), stroke: none)
      // element pt_43
      circle((8, 1.8), radius: 0.138, fill: rgb("#2563eb"), stroke: none)
      // element pt_44
      circle((8, 0.9), radius: 0.138, fill: rgb("#2563eb"), stroke: none)
      // element pt_45
      circle((8, 0), radius: 0.138, fill: rgb("#2563eb"), stroke: none)
      // element pt_46
      circle((8, -0.9), radius: 0.138, fill: rgb("#2563eb"), stroke: none)
      // element pt_47
      circle((8, -1.8), radius: 0.138, fill: rgb("#2563eb"), stroke: none)
      // element pt_48
      circle((8, -2.7), radius: 0.138, fill: rgb("#2563eb"), stroke: none)
      // element pt_49
      circle((8, -3.6), radius: 0.138, fill: rgb("#2563eb"), stroke: none)
      // element txt_50
      // element txt_51
      // element txt_52
    }))))
    content((0, -4.6), text(size: 9pt, fill: rgb("#000000"), "génération 0"))
    content((4, -4.6), text(size: 9pt, fill: rgb("#000000"), "génération 1"))
    content((8, -4.6), text(size: 9pt, fill: rgb("#000000"), "génération 2"))
  })
  ]
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 1), w: "1)", tete: [Le démarrage.])[#ubu-item(numbering("a)", 1), w: "a)")[Quelle est la nature de la suite $c$ ? Exprimer $c( n )$ en fonction de $n$.]
  #ubu-item(numbering("a)", 2), w: "a)")[Combien y a-t-il de nouveaux malades au bout de $30$ jours ?]
  #ubu-item(numbering("a)", 3), w: "a)")[À la calculatrice, trouver la première génération qui compte au moins un million de nouveaux malades. Au bout de combien de jours est-ce ?]]
  #ubu-item(numbering("1)", 2), w: "1)")[Calculer $c( 15 )$. Comparer avec la population de la France, environ $69$ millions d'habitants. Pourquoi ce modèle cesse-t-il d'être vrai au bout d'un certain temps ?]
  #ubu-item(numbering("1)", 3), w: "1)")[Après des mesures, chaque malade ne contamine plus que $0","8$ personne en moyenne. Il y a alors $1 thin 000$ malades. On note $d( n )$ le nombre de nouveaux malades, $n$ générations plus tard. Ainsi, $d(0)=1 thin 000$. Au bout de combien de jours une génération compte-t-elle moins de $10$ nouveaux malades pour la première fois ?]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 4), w: "1)", tete: [Une part $x$ de la population est protégée : ces personnes sont vaccinées ou déjà guéries. On suppose que leur protection est totale. Un malade ne contamine plus alors, en moyenne, que $R_0 times (1-x)$ personnes. L'épidémie recule quand ce nombre est plus petit que $1$.])[#ubu-item(numbering("a)", 1), w: "a)")[Avec $R_0=3$, à partir de quelle part de personnes protégées l'épidémie recule-t-elle ?]
  #ubu-item(numbering("a)", 2), w: "a)")[Pour la rougeole, $R_0$ est proche de $15$. Répondre à la même question. Que remarque-t-on ?]]

]



