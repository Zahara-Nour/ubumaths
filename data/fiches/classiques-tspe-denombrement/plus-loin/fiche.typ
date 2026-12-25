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
      [Dénombrement · Pour aller plus loin],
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
      [#text(size: 1.5em, weight: "bold")[Dénombrement · Pour aller plus loin]],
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
  #text(fill: rgb("#fc8f1b"), weight: "bold", size: 1.15em)[#smallcaps[Vers le supérieur]]
  #v(-0.6em)
  #line(length: 100%, stroke: 1.2pt + rgb("#fc8f1b"))
]

#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[1]],
    [#text(weight: "bold")[Les combinaisons avec répétition \[guided\]]],
    []
  )
]
#block(width: 100%, inset: 0pt, above: 0.5em)[
  #show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")
  #let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }
  #let ubu-item(num, body, w: "a)", tete: none) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let ligne(x) = [#h(-n)#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }
  #let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }
  #let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }
  #let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }
  // ubumark: fin de l’en-tête
  #block(sticky: true, above: 0pt, below: 0pt)
  #v(0pt, weak: true)
  Un glacier propose $5$ parfums, numérotés de $1$ à $5$. Une coupe contient $3$ boules. On peut prendre plusieurs fois le même parfum, et l'ordre des boules dans la coupe ne compte pas. Combien de coupes différentes peut-on commander ?
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Un k-uplet tient compte de l'ordre ; une combinaison interdit les répétitions. Aucun des deux ne convient ici. On appelle ces choix des *combinaisons avec répétition*, et on va apprendre à les compter.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)", tete: [*Une fausse piste.*])[#ubu-item(numbering("a)", 1), w: "a)")[On note d'abord les boules dans l'ordre où elles sont servies. Combien y a-t-il de triplets de parfums, répétitions permises ?]
  #ubu-item(numbering("a)", 2), w: "a)")[Un élève écrit : « L'ordre ne compte pas, donc je divise par $3!$. » Calculer son résultat. Pourquoi est-il forcément faux ?]
  #ubu-item(numbering("a)", 3), w: "a)")[Combien de triplets donnent la coupe « parfums $1$, $2$ et $3$ » ? la coupe « deux boules du parfum $1$ et une du parfum $2$ » ? la coupe « trois boules du parfum $1$ » ? Expliquer l'erreur de l'élève.]]
  #ubu-item(numbering("1)", 2), w: "1)")[*Un outil nouveau : les étoiles et les barres.*
  
  On passe devant les bacs dans l'ordre, du parfum $1$ au parfum $5$. On écrit la lettre E (une étoile) pour chaque boule prise, et la lettre B (une barre) chaque fois que l'on passe au bac suivant. Il y a $5$ bacs, donc on écrit $4$ barres.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  #emph[Exemple.]; Le mot EEBBEBB se lit ainsi : deux boules du parfum $1$, puis une barre ; aucune du parfum $2$, puis une barre ; une du parfum $3$, puis une barre ; aucune du parfum $4$, puis une barre ; aucune du parfum $5$.
  ]
  
  #ubu-item(numbering("a)", 1), w: "a)")[Quelle coupe correspond au mot BEBEBBE ? Quel mot correspond à la coupe « trois boules du parfum $4$ » ?]
  #ubu-item(numbering("a)", 2), w: "a)")[Expliquer pourquoi chaque coupe correspond à un mot et un seul formé de $3$ lettres E et de $4$ lettres B. En déduire qu'il y a $binom(7, 3)$ coupes, et calculer ce nombre.]
  #ubu-item(numbering("a)", 3), w: "a)")[Contrôler ce résultat : compter séparément les coupes qui ont trois parfums différents, exactement deux parfums, un seul parfum.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 3), w: "1)", tete: [*Le cas général.* Soit $n$ et $k$ deux entiers, $n gt.eq.slant 1$ et $k gt.eq.slant 1$. On choisit $k$ objets parmi $n$ sortes. Les répétitions sont permises et l'ordre ne compte pas.])[#ubu-item(numbering("a)", 1), w: "a)", tete: [Combien de lettres E et de lettres B contient le mot associé à un choix ? En déduire que le nombre de choix est :])[$ binom(n+k-1, k) $]
  #ubu-item(numbering("a)", 2), w: "a)")[Un domino porte deux nombres de $0$ à $6$, égaux ou non. Dans un jeu, chaque domino possible figure une seule fois. Combien y a-t-il de dominos ?]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 3), w: "a)", tete: [On distribue $10$ bonbons identiques à $4$ enfants. On note $x_1$, $x_2$, $x_3$, $x_4$ les nombres de bonbons reçus par chacun. Expliquer pourquoi le nombre de distributions est le nombre de solutions, en entiers naturels, de l'équation :])[$ x_1+x_2+x_3+x_4=10 $
  
  Calculer ce nombre.]
  #ubu-item(numbering("a)", 4), w: "a)")[Même question si chaque enfant doit recevoir au moins un bonbon. On pourra commencer par donner un bonbon à chacun.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 4), w: "1)", tete: [*Attention aux probabilités.* On lance trois dés équilibrés identiques. On note les trois nombres obtenus, sans tenir compte de l'ordre.])[#ubu-item(numbering("a)", 1), w: "a)")[Montrer qu'il y a $56$ résultats possibles.]
  #ubu-item(numbering("a)", 2), w: "a)")[Pour calculer une probabilité, on imagine que les dés sont de trois couleurs différentes. Combien y a-t-il alors de triplets équiprobables ? En déduire la probabilité d'obtenir trois $1$, puis celle d'obtenir deux $1$ et un $2$, puis celle d'obtenir un $1$, un $2$ et un $3$.]
  #ubu-item(numbering("a)", 3), w: "a)")[Un élève affirme : « Il y a $56$ résultats, donc chacun a une probabilité de $display(frac(1, 56))$. » Que lui répondre ?]]
  #ubu-item(numbering("1)", 5), w: "1)")[*Une seconde preuve.* On décrit un choix de $k$ objets par la liste de leurs numéros de sorte, rangés dans l'ordre croissant : $a_1 lt.eq.slant a_2 lt.eq.slant...lt.eq.slant a_k$, où chaque $a_i$ est un entier de $1$ à $n$. Par exemple, la coupe EEBBEBB est décrite par la liste $(1 thin ;1 thin ;3)$.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  On augmente le premier nombre de $0$, le deuxième de $1$, le troisième de $2$, et ainsi de suite : pour tout $i$ de $1$ à $k$, on pose $b_i=a_i+i-1$.
  ]
  
  #ubu-item(numbering("a)", 1), w: "a)")[Avec $n = 5$ et $k = 3$, calculer la liste $(b_1 thin ;b_2 thin ;b_3)$ obtenue à partir de $(1 thin ;1 thin ;3)$, de $(2 thin ;4 thin ;4)$ et de $(5 thin ;5 thin ;5)$.]
  #ubu-item(numbering("a)", 2), w: "a)")[Montrer que les nombres $b_1$, $b_2$, …, $b_k$ sont rangés dans l'ordre strictement croissant et sont compris entre $1$ et $n + k - 1$.]
  #ubu-item(numbering("a)", 3), w: "a)")[Réciproquement, on se donne des entiers $b_1<b_2<...<b_k$ compris entre $1$ et $n + k - 1$. Montrer qu'ils proviennent d'une liste $a_1 lt.eq.slant a_2 lt.eq.slant...lt.eq.slant a_k$ et d'une seule. Retrouver ainsi la formule de la question 3) a).]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 6), w: "1)", tete: [*Vérifier par un programme.*])[#ubu-item(numbering("a)", 1), w: "a)", tete: [Le programme suivant parcourt les listes croissantes de trois parfums. Compléter les pointillés, puis exécuter le programme.])[#ubu-code(```
  total = 0
  for p1 in range(1, 6):
      for p2 in range(......, 6):
          for p3 in range(......, 6):
              total = total + 1
  print(total)
  ```)]
  #ubu-item(numbering("a)", 2), w: "a)")[Comment le modifier pour retrouver le nombre de résultats des trois dés ?]]

]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[2]],
    [#text(weight: "bold")[Les combinaisons avec répétition \[autonomous\]]],
    []
  )
]
#block(width: 100%, inset: 0pt, above: 0.5em)[
  #show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")
  #let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }
  #let ubu-item(num, body, w: "a)", tete: none) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let ligne(x) = [#h(-n)#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }
  #let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }
  #let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }
  #let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }
  // ubumark: fin de l’en-tête
  #block(sticky: true, above: 0pt, below: 0pt)
  #v(0pt, weak: true)
  Un glacier propose $5$ parfums. Une coupe contient $3$ boules. On peut prendre plusieurs fois le même parfum, et l'ordre des boules ne compte pas. Un élève compte les coupes : « Il y a $5^3$ façons de choisir trois boules dans l'ordre. L'ordre ne compte pas, donc je divise par $3!$. » On va corriger son erreur et compter, plus généralement, les *combinaisons avec répétition*.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  *L'outil : les étoiles et les barres.* On passe devant les bacs dans l'ordre, du parfum $1$ au parfum $5$. On écrit la lettre E (une étoile) pour chaque boule prise, et la lettre B (une barre) chaque fois que l'on passe au bac suivant. #emph[Exemple.]; Le mot EEBBEBB contient $3$ étoiles et $4$ barres : deux boules du parfum $1$, aucune du parfum $2$, une du parfum $3$, aucune des parfums $4$ et $5$.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)", tete: [*Compter les coupes.* Montrer que le résultat de l'élève est impossible, et expliquer son erreur. À l'aide des étoiles et des barres, déterminer le nombre de coupes. Démontrer ensuite que, pour tous entiers $n gt.eq.slant 1$ et $k gt.eq.slant 1$, le nombre de façons de choisir $k$ objets parmi $n$ sortes, avec répétition et sans ordre, est :])[$ binom(n+k-1, k) $]
  #ubu-item(numbering("1)", 2), w: "1)")[*Partager des bonbons.* De combien de façons peut-on distribuer $10$ bonbons identiques à $4$ enfants ? Et si chaque enfant doit en recevoir au moins un ?]
  #ubu-item(numbering("1)", 3), w: "1)")[*Lancer trois dés.* On lance trois dés équilibrés identiques et on note les trois nombres obtenus, sans tenir compte de l'ordre. Combien y a-t-il de résultats possibles ? Un élève en déduit la probabilité d'obtenir un $1$, un $2$ et un $3$ en divisant $1$ par ce nombre. Expliquer son erreur et calculer la bonne probabilité. La comparer à la probabilité d'obtenir trois $1$.]

]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[3]],
    [#text(weight: "bold")[La formule du crible \[guided\]]],
    []
  )
]
#block(width: 100%, inset: 0pt, above: 0.5em)[
  #show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")
  #let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }
  #let ubu-item(num, body, w: "a)", tete: none) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let ligne(x) = [#h(-n)#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }
  #let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }
  #let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }
  #let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }
  // ubumark: fin de l’en-tête
  #block(sticky: true, above: 0pt, below: 0pt)
  #v(0pt, weak: true)
  Pour compter les éléments d'une réunion d'ensembles, on ajoute leurs nombres d'éléments. Mais un élément qui appartient à plusieurs ensembles est alors compté plusieurs fois. La *formule du crible* corrige ces répétitions.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  *Notation.* Le nombre d'éléments d'un ensemble fini $A$ se note $|A|$. Par exemple, si $A= brace.l 1 thin ;2 thin ;3 thin ;4 brace.r$ et $B= brace.l 3 thin ;4 thin ;5 brace.r$, alors $|A|=4$, $|B|=3$, $|A sect B|=2$ et $|A union B|=5$.
  ]
  
  #import "@preview/cetz:0.3.0"
  
  #align(center)[
  #cetz.canvas({
    import cetz.draw: *
    scale(x: 1.0833, y: 1.0833)
    rect((-3, -2.9), (3, 2.5), stroke: none)
    content((-3, 2.5), anchor: "north-west", box(width: 6.5cm, height: 5.85cm, clip: true, place(top + left, dx: -1cm, dy: -1cm, cetz.canvas({
      import cetz.draw: *
      scale(x: 1.0833, y: 1.0833)
      rect((-3.923, -3.823), (3.923, 3.423), stroke: none)
      // element circ_2
      circle((-1, 0.6), radius: 1.7, stroke: rgb("#2563eb") + 2pt, fill: none)
      // element circ_4
      circle((1, 0.6), radius: 1.7, stroke: rgb("#b65a00") + 2pt, fill: none)
      // element circ_6
      circle((0, -1), radius: 1.7, stroke: rgb("#000000") + 2pt, fill: none)
      // element txt_7
      // element txt_8
      // element txt_9
    }))))
    content((-1.8, 1), text(size: 9pt, fill: rgb("#2563eb"), "A"))
    content((1.8, 1), text(size: 9pt, fill: rgb("#b65a00"), "B"))
    content((0, -2), text(size: 9pt, fill: rgb("#000000"), "C"))
  })
  ]
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 1), w: "1)", tete: [*Deux, puis trois ensembles.* Soit $A$, $B$ et $C$ trois ensembles finis.])[#ubu-item(numbering("a)", 1), w: "a)")[Expliquer pourquoi $|A union B|=|A|+|B|-|A sect B|$.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [On admet que $(A union B) sect C$ est la réunion de $A sect C$ et de $B sect C$ (on peut le voir sur la figure). En appliquant deux fois la formule précédente, montrer que :])[#align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$|A union B union C|$], [$=$], [$|A|+|B|+|C|$], [],
    [], [], [$-|A sect B|-|A sect C|-|B sect C|$], [],
    [], [], [$+|A sect B sect C|$], []
  )]]
  #ubu-item(numbering("a)", 3), w: "a)")[Parmi les entiers de $1$ à $1 thin 000$, on note $A$ l'ensemble des multiples de $2$, $B$ celui des multiples de $3$ et $C$ celui des multiples de $5$. On admet que les entiers multiples à la fois de $2$ et de $3$ sont les multiples de $6$, et de même avec $10$, $15$ et $30$. Combien d'entiers de $1$ à $1 thin 000$ sont multiples de $2$, de $3$ ou de $5$ ? Combien ne sont multiples d'aucun de ces trois nombres ?]]
  #ubu-item(numbering("1)", 2), w: "1)")[*Le cas général.* On considère maintenant $n$ ensembles finis $A_1$, $A_2$, …, $A_n$. La *formule du crible* dit que l'on obtient le nombre d'éléments de leur réunion ainsi : on ajoute les nombres d'éléments des ensembles ; on retranche ceux de toutes les intersections de deux ensembles ; on ajoute ceux de toutes les intersections de trois ensembles ; et ainsi de suite, en alternant les signes, jusqu'à l'intersection des $n$ ensembles.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Pour la démontrer, on prend un élément $x$ de la réunion et on cherche combien de fois il est compté. On note $r$ le nombre d'ensembles qui contiennent $x$, avec $r gt.eq.slant 1$.
  ]
  
  #ubu-item(numbering("a)", 1), w: "a)")[On suppose que $r = 3$. Combien de fois $x$ est-il compté dans les ensembles seuls ? dans les intersections de deux ensembles ? de trois ensembles ? de quatre ensembles ou plus ? Quel est le bilan ?]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [Dans le cas général, expliquer pourquoi le bilan est le nombre suivant, où le signe du dernier terme est $+$ si $r$ est impair et $-$ si $r$ est pair :])[$ binom(r, 1)-binom(r, 2)+binom(r, 3)-...plus.minus binom(r, r) $]
  #ubu-item(numbering("a)", 3), w: "a)")[Soit $S$ un ensemble à $r$ éléments. On fixe un élément $s$ de $S$. À chaque partie $T$ de $S$, on associe la partie obtenue en changeant la présence de $s$ : on enlève $s$ s'il est dans $T$, on l'ajoute sinon. Par exemple, si $S= brace.l s thin ;t brace.r$, la partie $brace.l t brace.r$ est associée à $brace.l s thin ;t brace.r$, et l'ensemble vide à $brace.l s brace.r$. Montrer que $S$ a autant de parties ayant un nombre pair d'éléments que de parties ayant un nombre impair d'éléments.]
  #ubu-item(numbering("a)", 4), w: "a)")[En déduire que $x$ est compté exactement une fois, puis conclure.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 3), w: "1)", tete: [*Des cadeaux pour tous.* On distribue $5$ cadeaux tous différents à $3$ enfants, numérotés de $1$ à $3$. On veut compter les distributions où chaque enfant reçoit au moins un cadeau.])[#ubu-item(numbering("a)", 1), w: "a)")[Combien y a-t-il de distributions en tout, si un enfant peut ne rien recevoir ?]
  #ubu-item(numbering("a)", 2), w: "a)")[On note $A_i$ l'ensemble des distributions où l'enfant numéro $i$ ne reçoit rien. Calculer $|A_1|$, $|A_1 sect A_2|$ et $|A_1 sect A_2 sect A_3|$.]
  #ubu-item(numbering("a)", 3), w: "a)")[À l'aide de la formule du crible, calculer le nombre de distributions où un enfant au moins ne reçoit rien. Conclure.]
  #ubu-item(numbering("a)", 4), w: "a)")[Reprendre la question avec $6$ cadeaux différents et $4$ enfants.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 4), w: "1)", tete: [*Voir les six faces.* On lance $10$ fois un dé équilibré à six faces. On cherche la probabilité que chacune des six faces sorte au moins une fois.])[#ubu-item(numbering("a)", 1), w: "a)")[Décrire l'univers et donner le nombre d'issues.]
  #ubu-item(numbering("a)", 2), w: "a)")[On choisit $k$ faces, avec $1 lt.eq.slant k lt.eq.slant 6$. Combien d'issues ne contiennent aucune de ces $k$ faces ?]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 3), w: "a)", tete: [En déduire que le nombre d'issues où les six faces apparaissent est :])[#align(center)[#grid(
    columns: (auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, left + horizon),
    [$$], [$6^(10)-6 times 5^(10)+15 times 4^(10)$],
    [$$], [$-20 times 3^(10)+15 times 2^(10)-6$]
  )]
  
  Calculer la probabilité cherchée. On donnera une valeur approchée à $0","001$ près.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 5), w: "1)", tete: [*Combien de lancers ?* On lance maintenant le dé $m$ fois. On cherche le plus petit entier $m$ pour lequel on a plus d'une chance sur deux de voir les six faces.])[#ubu-item(numbering("a)", 1), w: "a)", tete: [En Python, `comb(6, k)` renvoie $binom(6, k)$. Compléter le programme.])[#ubu-code(```
  from math import comb
  
  def proba(m):
      total = 0
      for k in range(0, 7):
          signe = (-1) ** k
          nombre = ............
          total = total + signe * nombre
      return total / 6 ** m
  
  m = 6
  while proba(m) <= 0.5:
      m = ......
  print(m, proba(m))
  ```)]
  #ubu-item(numbering("a)", 2), w: "a)")[Exécuter le programme et conclure.]]

]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[4]],
    [#text(weight: "bold")[La formule du crible \[autonomous\]]],
    []
  )
]
#block(width: 100%, inset: 0pt, above: 0.5em)[
  #show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")
  #let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }
  #let ubu-item(num, body, w: "a)", tete: none) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let ligne(x) = [#h(-n)#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }
  #let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }
  #let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }
  #let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }
  // ubumark: fin de l’en-tête
  #block(sticky: true, above: 0pt, below: 0pt)
  #v(0pt, weak: true)
  Pour compter les éléments d'une réunion d'ensembles, il faut éviter de compter plusieurs fois le même élément. C'est le rôle de la *formule du crible*.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  *L'outil.* Le nombre d'éléments d'un ensemble fini $A$ se note $|A|$. Pour deux ensembles, un élément commun est compté deux fois dans la somme $|A|+|B|$, donc :
  ]
  
  $ |A union B|=|A|+|B|-|A sect B| $
  
  Par exemple, si $A= brace.l 1 thin ;2 thin ;3 thin ;4 brace.r$ et $B= brace.l 3 thin ;4 thin ;5 brace.r$, alors $|A union B|=4+3-2=5$.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  *Le cas général.* Pour $n$ ensembles finis $A_1$, $A_2$, …, $A_n$, on obtient le nombre d'éléments de la réunion ainsi : on ajoute les nombres d'éléments des ensembles ; on retranche ceux de toutes les intersections de deux ensembles ; on ajoute ceux de toutes les intersections de trois ensembles ; et ainsi de suite, en alternant les signes, jusqu'à l'intersection des $n$ ensembles.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)")[*Trois ensembles.* Écrire la formule pour trois ensembles $A$, $B$ et $C$, et la démontrer à partir de la formule pour deux ensembles. On admet que $(A union B) sect C$ est la réunion de $A sect C$ et de $B sect C$. Combien d'entiers de $1$ à $1 thin 000$ ne sont multiples ni de $2$, ni de $3$, ni de $5$ ? On admet que les multiples communs à $2$ et $3$ sont les multiples de $6$, et de même avec $10$, $15$ et $30$.]
  #ubu-item(numbering("1)", 2), w: "1)")[*La démonstration générale.* Soit $S$ un ensemble à $r$ éléments, avec $r gt.eq.slant 1$, et $s$ un élément fixé de $S$. À chaque partie de $S$, on associe la partie obtenue en enlevant $s$ s'il est présent, en l'ajoutant sinon. En déduire que $S$ a autant de parties ayant un nombre pair d'éléments que de parties ayant un nombre impair d'éléments. Démontrer ensuite la formule du crible : on prendra un élément $x$ de la réunion, on notera $r$ le nombre d'ensembles qui le contiennent, et on montrera que $x$ est compté exactement une fois.]
  #ubu-item(numbering("1)", 3), w: "1)")[*Des cadeaux pour tous.* On distribue $5$ cadeaux tous différents à $3$ enfants. Combien de distributions donnent au moins un cadeau à chaque enfant ? On pourra introduire, pour chaque enfant, l'ensemble des distributions où il ne reçoit rien. Même question avec $6$ cadeaux différents et $4$ enfants.]
  #ubu-item(numbering("1)", 4), w: "1)")[*Voir les six faces.* On lance $10$ fois un dé équilibré à six faces. Calculer la probabilité que chacune des six faces sorte au moins une fois. Avec un programme ou une calculatrice, trouver le plus petit nombre de lancers pour lequel cette probabilité dépasse $display(frac(1, 2))$.]

]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, sticky: true, above: 3.5em, below: 1em)[
  #text(fill: rgb("#fc8f1b"), weight: "bold", size: 1.15em)[#smallcaps[Au-delà du programme]]
  #v(-0.6em)
  #line(length: 100%, stroke: 1.2pt + rgb("#fc8f1b"))
]

#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[5]],
    [#text(weight: "bold")[Les nombres de Catalan \[guided\]]],
    []
  )
]
#block(width: 100%, inset: 0pt, above: 0.5em)[
  #show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")
  #let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }
  #let ubu-item(num, body, w: "a)", tete: none) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let ligne(x) = [#h(-n)#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }
  #let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }
  #let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }
  #let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }
  // ubumark: fin de l’en-tête
  #block(sticky: true, above: 0pt, below: 0pt)
  #v(0pt, weak: true)
  À un guichet, une entrée coûte $5$ €. Une file de $2 n$ clients attend, avec $n gt.eq.slant 1$ : $n$ clients ont un seul billet, de $5$ €, et les $n$ autres ont un seul billet, de $10$ €. La caisse est vide au départ. Chaque client qui paie avec $10$ € doit recevoir un billet de $5$ €. Dans combien d'ordres la file peut-elle passer sans que le caissier soit bloqué ?
  
  *Le code.* On écrit une lettre par client, dans l'ordre de la file : M (« monte ») s'il paie avec un billet de $5$ €, D (« descend ») s'il paie avec un billet de $10$ €. Une file est donc un mot formé de $n$ lettres M et de $n$ lettres D.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  On trace le chemin correspondant : il part de la hauteur $0$, monte de $1$ pour chaque M et descend de $1$ pour chaque D. La hauteur est le nombre de billets de $5$ € dans la caisse. On dit que la file *passe* si la hauteur n'est jamais négative ; sinon, elle est *bloquée*. On note $c(n)$ le nombre de files de $2 n$ clients qui passent : ce sont les *nombres de Catalan*.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)", tete: [*Des files courtes.*])[#ubu-item(numbering("a)", 1), w: "a)")[Calculer les hauteurs successives pour les files MMDD et MDDM. Laquelle passe ?]
  #ubu-item(numbering("a)", 2), w: "a)")[Écrire la liste des files qui passent pour $n = 1$, $n = 2$, puis $n = 3$. En déduire $c(1)$, $c(2)$ et $c(3)$.]
  #ubu-item(numbering("a)", 3), w: "a)")[Expliquer pourquoi il y a en tout $binom(2n, n)$ files de $2 n$ clients, bloquées ou non.]]
  #ubu-item(numbering("1)", 2), w: "1)")[*Un outil nouveau : la réflexion.* On trace maintenant le chemin en entier, même pour une file bloquée. Ce chemin descend sous la hauteur $0$ : comme il varie de $1$ à chaque pas, il passe par la hauteur $-1$. On repère son *premier* passage à $-1$. On garde le début du chemin jusqu'à ce passage ; dans toute la suite, on remplace chaque M par un D et chaque D par un M. La suite du chemin est ainsi remplacée par son symétrique par rapport à la droite de hauteur $-1$. Le nouveau chemin s'appelle le *chemin réfléchi*.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Sur la figure, la file est MDDMMMDD (en bleu). La fin du chemin réfléchi est en pointillés orange.
  ]
  
  #import "@preview/cetz:0.3.0"
  
  #align(center)[
  #cetz.canvas({
    import cetz.draw: *
    scale(x: 0.6842, y: 0.6842)
    rect((-1, -4.5), (8.5, 2.5), stroke: none)
    // grille
    line((-1, -4.5), (-1, 2.5), stroke: 0.3pt + luma(205))
    line((0, -4.5), (0, 2.5), stroke: 0.3pt + luma(205))
    line((1, -4.5), (1, 2.5), stroke: 0.3pt + luma(205))
    line((2, -4.5), (2, 2.5), stroke: 0.3pt + luma(205))
    line((3, -4.5), (3, 2.5), stroke: 0.3pt + luma(205))
    line((4, -4.5), (4, 2.5), stroke: 0.3pt + luma(205))
    line((5, -4.5), (5, 2.5), stroke: 0.3pt + luma(205))
    line((6, -4.5), (6, 2.5), stroke: 0.3pt + luma(205))
    line((7, -4.5), (7, 2.5), stroke: 0.3pt + luma(205))
    line((8, -4.5), (8, 2.5), stroke: 0.3pt + luma(205))
    line((-1, -4), (8.5, -4), stroke: 0.3pt + luma(205))
    line((-1, -3), (8.5, -3), stroke: 0.3pt + luma(205))
    line((-1, -2), (8.5, -2), stroke: 0.3pt + luma(205))
    line((-1, -1), (8.5, -1), stroke: 0.3pt + luma(205))
    line((-1, 0), (8.5, 0), stroke: 0.3pt + luma(205))
    line((-1, 1), (8.5, 1), stroke: 0.3pt + luma(205))
    line((-1, 2), (8.5, 2), stroke: 0.3pt + luma(205))
    content((-1, 2.5), anchor: "north-west", box(width: 6.5cm, height: 4.789cm, clip: true, place(top + left, dx: -1cm, dy: -1cm, cetz.canvas({
      import cetz.draw: *
      scale(x: 0.6842, y: 0.6842)
      rect((-2.462, -5.962), (9.962, 3.962), stroke: none)
      // element seg_3
      line((0, 0), (8, 0), stroke: rgb("#000000") + 2pt)
      // element seg_6
      line((0, -1), (8, -1), stroke: rgb("#6c727e") + 2pt)
      // element seg_9
      line((0, 0), (1, 1), stroke: rgb("#2563eb") + 3pt)
      // element seg_12
      line((1, 1), (2, 0), stroke: rgb("#2563eb") + 3pt)
      // element seg_15
      line((2, 0), (3, -1), stroke: rgb("#2563eb") + 3pt)
      // element seg_18
      line((3, -1), (4, 0), stroke: rgb("#2563eb") + 3pt)
      // element seg_21
      line((4, 0), (5, 1), stroke: rgb("#2563eb") + 3pt)
      // element seg_24
      line((5, 1), (6, 2), stroke: rgb("#2563eb") + 3pt)
      // element seg_27
      line((6, 2), (7, 1), stroke: rgb("#2563eb") + 3pt)
      // element seg_30
      line((7, 1), (8, 0), stroke: rgb("#2563eb") + 3pt)
      // element seg_33
      line((3, -1), (4, -2), stroke: (paint: rgb("#b65a00"), thickness: 3pt, dash: "dotted"))
      // element seg_36
      line((4, -2), (5, -3), stroke: (paint: rgb("#b65a00"), thickness: 3pt, dash: "dotted"))
      // element seg_39
      line((5, -3), (6, -4), stroke: (paint: rgb("#b65a00"), thickness: 3pt, dash: "dotted"))
      // element seg_42
      line((6, -4), (7, -3), stroke: (paint: rgb("#b65a00"), thickness: 3pt, dash: "dotted"))
      // element seg_45
      line((7, -3), (8, -2), stroke: (paint: rgb("#b65a00"), thickness: 3pt, dash: "dotted"))
      // element txt_46
      // element txt_47
    }))))
    content((-0.5, 0), text(size: 9pt, fill: rgb("#000000"), "0"))
    content((-0.5, -1), text(size: 9pt, fill: rgb("#000000"), "-1"))
  })
  ]
  
  #ubu-item(numbering("a)", 1), w: "a)")[Après combien de clients le chemin bleu atteint-il $-1$ pour la première fois ? Écrire le mot du chemin réfléchi. À quelle hauteur finit-il ?]
  #ubu-item(numbering("a)", 2), w: "a)")[Montrer que le chemin réfléchi d'une file bloquée finit toujours à la hauteur $-2$. En déduire qu'il contient $n - 1$ lettres M et $n + 1$ lettres D.]
  #ubu-item(numbering("a)", 3), w: "a)")[Réciproquement, on prend un chemin de $2 n$ pas, formé de $n - 1$ lettres M et de $n + 1$ lettres D. Expliquer pourquoi il passe par la hauteur $-1$, puis pourquoi il est le chemin réfléchi d'une file bloquée et d'une seule.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 4), w: "a)", tete: [En déduire le nombre de files bloquées, puis que :])[$ c(n)=binom(2n, n)-binom(2n, n+1) $]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 3), w: "1)", tete: [*Une formule et une probabilité.*])[#ubu-item(numbering("a)", 1), w: "a)", tete: [Montrer que $binom(2n, n+1)=display(frac(n, n+1))binom(2n, n)$. En déduire que :])[$ c(n)=frac(1, n+1)binom(2n, n) $]
  #ubu-item(numbering("a)", 2), w: "a)")[Vérifier cette formule pour $n = 3$, puis calculer $c(4)$, $c(5)$ et $c(6)$.]
  #ubu-item(numbering("a)", 3), w: "a)")[Les clients se rangent au hasard : tous les ordres de M et de D sont équiprobables. Quelle est la probabilité que la file passe ? La calculer pour $20$ clients. Que devient-elle quand $n$ tend vers $+infinity$ ?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 4), w: "1)", tete: [*Une relation entre les nombres de Catalan.* On pose $c(0)=1$ : une file vide passe. On prend une file de $2 n + 2$ clients qui passe, avec $n gt.eq.slant 0$, et on la coupe au *premier retour* à la hauteur $0$ après le départ.])[#ubu-item(numbering("a)", 1), w: "a)")[Expliquer pourquoi cette file s'écrit M, puis X, puis D, puis Y, où X et Y sont deux files qui passent, éventuellement vides, et où le D est le premier retour à $0$.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [On suppose que X compte $2 k$ clients. Combien Y en compte-t-elle ? En déduire que :])[#align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$c(n+1)$], [$=$], [$c(0) times c(n)$], [],
    [], [], [$+c(1) times c(n-1)$], [],
    [], [], [$+...+c(n) times c(0)$], []
  )]]
  #ubu-item(numbering("a)", 3), w: "a)")[Retrouver $c(4)$ avec cette relation.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 5), w: "1)", tete: [*Les mêmes nombres ailleurs.*])[#ubu-item(numbering("a)", 1), w: "a)")[Une écriture formée de parenthèses est correcte si chaque parenthèse ouverte est refermée plus loin, comme `(())()`. L'écriture `())(` ne l'est pas. Expliquer pourquoi il y a $c(n)$ écritures correctes avec $n$ paires de parenthèses. Les écrire toutes pour $n = 3$.]
  #ubu-item(numbering("a)", 2), w: "a)")[On découpe un polygone convexe en triangles en traçant des diagonales qui ne se coupent pas à l'intérieur du polygone. Les sommets sont numérotés. On note $t(m)$ le nombre de découpages d'un polygone à $m$ côtés, donc $t(3)=1$. On convient que $t(2)=1$ : un segment n'a rien à découper. À l'aide de dessins, trouver $t(4)$ et $t(5)$.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 3), w: "a)", tete: [Soit $n$ un entier naturel. On fixe un côté d'un polygone à $n + 3$ côtés. Dans un découpage, ce côté appartient à un seul triangle. Ce triangle laisse $k$ sommets d'un côté et $n - k$ de l'autre. Montrer que :])[#align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$t(n+3)$], [$=$], [$t(2) times t(n+2)$], [],
    [], [], [$+t(3) times t(n+1)$], [],
    [], [], [$+...+t(n+2) times t(2)$], []
  )]
  
  En déduire que $t(n+2)=c(n)$ pour tout entier naturel $n$. De combien de façons peut-on découper un hexagone ?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 6), w: "1)", tete: [*Un programme.* La fonction `catalan(m)` renvoie la liste des nombres $c(0)$, $c(1)$, …, $c(m)$, calculés avec la relation de la question 4). Compléter les pointillés, puis exécuter `catalan(10)`.])[#ubu-code(```
  def catalan(m):
      c = [1]
      for n in range(m):
          somme = 0
          for k in range(n + 1):
              somme = somme + ......
          c.append(somme)
      return c
  
  print(catalan(10))
  ```)]

]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[6]],
    [#text(weight: "bold")[Les nombres de Catalan \[autonomous\]]],
    []
  )
]
#block(width: 100%, inset: 0pt, above: 0.5em)[
  #show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")
  #let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }
  #let ubu-item(num, body, w: "a)", tete: none) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let ligne(x) = [#h(-n)#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }
  #let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }
  #let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }
  #let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }
  // ubumark: fin de l’en-tête
  #block(sticky: true, above: 0pt, below: 0pt)
  #v(0pt, weak: true)
  À un guichet, une entrée coûte $5$ €. Une file de $2 n$ clients attend, avec $n gt.eq.slant 1$ : $n$ clients ont un seul billet, de $5$ €, et les $n$ autres ont un seul billet, de $10$ €. La caisse est vide au départ. Chaque client qui paie avec $10$ € doit recevoir un billet de $5$ €. On écrit une lettre par client : M (« monte ») pour un billet de $5$ €, D (« descend ») pour un billet de $10$ €. On trace le chemin qui part de la hauteur $0$, monte de $1$ pour chaque M et descend de $1$ pour chaque D : la hauteur est le nombre de billets de $5$ € dans la caisse. La file *passe* si la hauteur n'est jamais négative ; sinon, elle est *bloquée*. On note $c(n)$ le nombre de files qui passent. Par exemple, $c(2)=2$ : MMDD et MDMD passent, mais MDDM est bloquée au troisième client.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  *L'outil : la réflexion.* On trace en entier le chemin d'une file bloquée. Comme il varie de $1$ à chaque pas, il passe par la hauteur $-1$. On garde le début du chemin jusqu'à son *premier* passage à $-1$ ; dans toute la suite, on échange les M et les D. La suite du chemin est ainsi remplacée par son symétrique par rapport à la droite de hauteur $-1$. Sur la figure, la file MDDMMMDD (en bleu) devient MDDDDDMM (fin en pointillés orange).
  ]
  
  #import "@preview/cetz:0.3.0"
  
  #align(center)[
  #cetz.canvas({
    import cetz.draw: *
    scale(x: 0.6842, y: 0.6842)
    rect((-1, -4.5), (8.5, 2.5), stroke: none)
    // grille
    line((-1, -4.5), (-1, 2.5), stroke: 0.3pt + luma(205))
    line((0, -4.5), (0, 2.5), stroke: 0.3pt + luma(205))
    line((1, -4.5), (1, 2.5), stroke: 0.3pt + luma(205))
    line((2, -4.5), (2, 2.5), stroke: 0.3pt + luma(205))
    line((3, -4.5), (3, 2.5), stroke: 0.3pt + luma(205))
    line((4, -4.5), (4, 2.5), stroke: 0.3pt + luma(205))
    line((5, -4.5), (5, 2.5), stroke: 0.3pt + luma(205))
    line((6, -4.5), (6, 2.5), stroke: 0.3pt + luma(205))
    line((7, -4.5), (7, 2.5), stroke: 0.3pt + luma(205))
    line((8, -4.5), (8, 2.5), stroke: 0.3pt + luma(205))
    line((-1, -4), (8.5, -4), stroke: 0.3pt + luma(205))
    line((-1, -3), (8.5, -3), stroke: 0.3pt + luma(205))
    line((-1, -2), (8.5, -2), stroke: 0.3pt + luma(205))
    line((-1, -1), (8.5, -1), stroke: 0.3pt + luma(205))
    line((-1, 0), (8.5, 0), stroke: 0.3pt + luma(205))
    line((-1, 1), (8.5, 1), stroke: 0.3pt + luma(205))
    line((-1, 2), (8.5, 2), stroke: 0.3pt + luma(205))
    content((-1, 2.5), anchor: "north-west", box(width: 6.5cm, height: 4.789cm, clip: true, place(top + left, dx: -1cm, dy: -1cm, cetz.canvas({
      import cetz.draw: *
      scale(x: 0.6842, y: 0.6842)
      rect((-2.462, -5.962), (9.962, 3.962), stroke: none)
      // element seg_3
      line((0, 0), (8, 0), stroke: rgb("#000000") + 2pt)
      // element seg_6
      line((0, -1), (8, -1), stroke: rgb("#6c727e") + 2pt)
      // element seg_9
      line((0, 0), (1, 1), stroke: rgb("#2563eb") + 3pt)
      // element seg_12
      line((1, 1), (2, 0), stroke: rgb("#2563eb") + 3pt)
      // element seg_15
      line((2, 0), (3, -1), stroke: rgb("#2563eb") + 3pt)
      // element seg_18
      line((3, -1), (4, 0), stroke: rgb("#2563eb") + 3pt)
      // element seg_21
      line((4, 0), (5, 1), stroke: rgb("#2563eb") + 3pt)
      // element seg_24
      line((5, 1), (6, 2), stroke: rgb("#2563eb") + 3pt)
      // element seg_27
      line((6, 2), (7, 1), stroke: rgb("#2563eb") + 3pt)
      // element seg_30
      line((7, 1), (8, 0), stroke: rgb("#2563eb") + 3pt)
      // element seg_33
      line((3, -1), (4, -2), stroke: (paint: rgb("#b65a00"), thickness: 3pt, dash: "dotted"))
      // element seg_36
      line((4, -2), (5, -3), stroke: (paint: rgb("#b65a00"), thickness: 3pt, dash: "dotted"))
      // element seg_39
      line((5, -3), (6, -4), stroke: (paint: rgb("#b65a00"), thickness: 3pt, dash: "dotted"))
      // element seg_42
      line((6, -4), (7, -3), stroke: (paint: rgb("#b65a00"), thickness: 3pt, dash: "dotted"))
      // element seg_45
      line((7, -3), (8, -2), stroke: (paint: rgb("#b65a00"), thickness: 3pt, dash: "dotted"))
      // element txt_46
      // element txt_47
    }))))
    content((-0.5, 0), text(size: 9pt, fill: rgb("#000000"), "0"))
    content((-0.5, -1), text(size: 9pt, fill: rgb("#000000"), "-1"))
  })
  ]
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 1), w: "1)", tete: [*Compter les files.* Écrire toutes les files qui passent pour $n = 3$. Montrer que le chemin obtenu à partir d'une file bloquée finit à la hauteur $-2$, et que tout chemin de $2 n$ pas qui finit à $-2$ provient d'une file bloquée et d'une seule. En déduire que :])[#align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$c(n)$], [$=$], [$binom(2n, n)-binom(2n, n+1)$], [],
    [], [$=$], [$display(frac(1, n+1))binom(2n, n)$], []
  )]]
  #ubu-item(numbering("1)", 2), w: "1)")[*Une probabilité.* Les clients se rangent au hasard : tous les ordres de M et de D sont équiprobables. Calculer la probabilité que la file passe, puis sa valeur pour $20$ clients. Que devient-elle pour une file de plus en plus longue ?]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 3), w: "1)", tete: [*Une relation.* On pose $c(0)=1$ : une file vide passe. En coupant une file de $2 n + 2$ clients à son premier retour à la hauteur $0$ après le départ, montrer que, pour tout entier naturel $n$ :])[#align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$c(n+1)$], [$=$], [$c(0) times c(n)$], [],
    [], [], [$+c(1) times c(n-1)$], [],
    [], [], [$+...+c(n) times c(0)$], []
  )]]
  #ubu-item(numbering("1)", 4), w: "1)")[*Découper un polygone.* On découpe un polygone convexe en triangles en traçant des diagonales qui ne se coupent pas à l'intérieur du polygone. Les sommets sont numérotés. On note $t(m)$ le nombre de découpages d'un polygone à $m$ côtés. Ainsi $t(3)=1$ et $t(4)=2$ ; on convient que $t(2)=1$, car un segment n'a rien à découper. En étudiant le triangle qui contient un côté fixé, trouver une relation analogue à celle de la question 3). En déduire que $t(n+2)=c(n)$ pour tout entier naturel $n$, puis le nombre de découpages d'un hexagone.]

]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[7]],
    [#text(weight: "bold")[Le petit théorème de Fermat par des colliers de perles \[guided\]]],
    []
  )
]
#block(width: 100%, inset: 0pt, above: 0.5em)[
  #show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")
  #let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }
  #let ubu-item(num, body, w: "a)", tete: none) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let ligne(x) = [#h(-n)#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }
  #let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }
  #let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }
  #let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }
  // ubumark: fin de l’en-tête
  #block(sticky: true, above: 0pt, below: 0pt)
  #v(0pt, weak: true)
  On prend un nombre premier $p$ et un entier $a gt.eq.slant 1$. On doit à Pierre de Fermat, au XVIIe siècle, un résultat qui revient à dire que $p$ divise toujours $a^p-a$. On va le démontrer sans aucun calcul sur les puissances : il suffit d'enfiler des perles.
  
  *Les rangées.* On dispose de perles de $a$ couleurs différentes, en quantité illimitée. Une *rangée* de $p$ perles est un $p$-uplet de couleurs. On note chaque couleur par une lettre : BBO désigne deux perles bleues suivies d'une perle orange.
  
  *Le décalage.* Décaler une rangée de $1$, c'est faire passer sa première perle à la fin. Par exemple, BBO devient BOB, puis OBB, puis de nouveau BBO. Décaler de $k$, c'est recommencer $k$ fois ; décaler une rangée de $p$ perles de $p$ redonne la rangée de départ. La *famille* d'une rangée est l'ensemble des rangées que l'on obtient en la décalant.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  *Le collier.* On ferme une rangée pour former un collier. Deux rangées donnent le même collier, à une rotation près, quand elles sont dans la même famille. Sur la figure, on lit dans le sens des aiguilles d'une montre. À partir de la perle du haut, on lit BBOBO ; à partir de la suivante, on lit BOBOB, qui est de la même famille.
  ]
  
  #import "@preview/cetz:0.3.0"
  
  #align(center)[
  #cetz.canvas({
    import cetz.draw: *
    scale(x: 1.4773, y: 1.4773)
    rect((-2.2, -1.9), (2.2, 2.2), stroke: none)
    content((-2.2, 2.2), anchor: "north-west", box(width: 6.5cm, height: 6.057cm, clip: true, place(top + left, dx: -1cm, dy: -1cm, cetz.canvas({
      import cetz.draw: *
      scale(x: 1.4773, y: 1.4773)
      rect((-2.877, -2.577), (2.877, 2.877), stroke: none)
      // element seg_3
      line((0.291, 1.288), (1.135, 0.675), stroke: rgb("#6c727e") + 2pt)
      // element seg_6
      line((1.315, 0.121), (0.993, -0.871), stroke: rgb("#6c727e") + 2pt)
      // element seg_9
      line((0.522, -1.214), (-0.522, -1.214), stroke: rgb("#6c727e") + 2pt)
      // element seg_12
      line((-0.993, -0.871), (-1.315, 0.121), stroke: rgb("#6c727e") + 2pt)
      // element seg_15
      line((-1.135, 0.675), (-0.291, 1.288), stroke: rgb("#6c727e") + 2pt)
      // element circ_17
      circle((0, 1.5), radius: 0.36, stroke: rgb("#2563eb") + 3pt, fill: none)
      // element circ_20
      circle((1.427, 0.464), radius: 0.36, stroke: rgb("#2563eb") + 3pt, fill: none)
      // element circ_23
      circle((0.882, -1.214), radius: 0.36, stroke: rgb("#b65a00") + 3pt, fill: none)
      // element circ_26
      circle((-0.882, -1.214), radius: 0.36, stroke: rgb("#2563eb") + 3pt, fill: none)
      // element circ_29
      circle((-1.427, 0.464), radius: 0.36, stroke: rgb("#b65a00") + 3pt, fill: none)
      // element txt_18
      // element txt_21
      // element txt_24
      // element txt_27
      // element txt_30
    }))))
    content((0, 1.5), text(size: 9pt, fill: rgb("#2563eb"), "B"))
    content((1.427, 0.464), text(size: 9pt, fill: rgb("#2563eb"), "B"))
    content((0.882, -1.214), text(size: 9pt, fill: rgb("#b65a00"), "O"))
    content((-0.882, -1.214), text(size: 9pt, fill: rgb("#2563eb"), "B"))
    content((-1.427, 0.464), text(size: 9pt, fill: rgb("#b65a00"), "O"))
  })
  ]
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 1), w: "1)", tete: [*Des exemples.*])[#ubu-item(numbering("a)", 1), w: "a)")[On prend $p = 3$ et $a = 2$ couleurs, B et O. Écrire les $8$ rangées et les regrouper par familles. Combien y a-t-il de colliers ?]
  #ubu-item(numbering("a)", 2), w: "a)")[On prend maintenant des rangées de $4$ perles. Écrire la famille de BBOO, puis celle de BOBO. Que remarque-t-on ?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 2), w: "1)", tete: [*La taille d'une famille.* Soit $p$ un nombre premier. On prend une rangée de $p$ perles. On note $s$ le plus petit entier, compris entre $1$ et $p$, tel que le décalage de $s$ redonne la rangée de départ.])[#ubu-item(numbering("a)", 1), w: "a)")[Pourquoi un tel entier $s$ existe-t-il ?]
  #ubu-item(numbering("a)", 2), w: "a)")[On écrit la division euclidienne de $p$ par $s$ : $p=s times q+r$, avec $0 lt.eq.slant r<s$. Expliquer pourquoi le décalage de $r$ redonne la rangée de départ. En déduire que $r = 0$, puis que $s = 1$ ou $s = p$.]
  #ubu-item(numbering("a)", 3), w: "a)")[Montrer que $s = 1$ si, et seulement si, toutes les perles sont de la même couleur. On dit alors que la rangée est *unicolore*. Combien de rangées contient sa famille ?]
  #ubu-item(numbering("a)", 4), w: "a)")[On suppose que $s = p$. Montrer que les rangées obtenues par les décalages de $0$, $1$, $2$, …, $p - 1$ sont toutes différentes. Combien de rangées contient la famille ?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 3), w: "1)", tete: [*Le petit théorème de Fermat.* Chaque rangée appartient à une seule famille, car on peut revenir en arrière : décaler de $k$, puis de $p - k$, redonne la rangée de départ.])[#ubu-item(numbering("a)", 1), w: "a)")[Combien y a-t-il de rangées en tout ? de rangées qui ne sont pas unicolores ? En déduire que, si $p$ est premier, alors $p$* divise *$a^p-a$.]
  #ubu-item(numbering("a)", 2), w: "a)")[Montrer que le nombre de colliers différents, à une rotation près, est $display(frac(a^p-a, p))+a$. Calculer ce nombre pour $5$ perles et $3$ couleurs.]
  #ubu-item(numbering("a)", 3), w: "a)")[On admet le résultat suivant : si un nombre premier divise un produit de deux entiers, alors il divise au moins l'un des deux. Montrer que, si $p$ ne divise pas $a$, alors $p$ divise $a^(p-1)-1$.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 4), w: "1)", tete: [*Un test pour les nombres premiers.* Soit $n$ un entier, $n gt.eq.slant 2$. On regarde si $n$ divise $2^n-2$.])[#ubu-item(numbering("a)", 1), w: "a)")[Que peut-on affirmer si $n$ ne divise pas $2^n-2$ ? Appliquer ce test à $n = 9$.]
  #ubu-item(numbering("a)", 2), w: "a)")[En Python, `pow(2, n, n)` renvoie le reste de la division euclidienne de $2^n$ par $n$. L'instruction `pow(2, 341, 341)` renvoie $2$. Que peut-on en déduire pour $2^(341)-2$ ?]
  #ubu-item(numbering("a)", 3), w: "a)")[Calculer $11 times 31$. Quand un nombre réussit le test, est-il forcément premier ?]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 5), w: "1)", tete: [*Compter les colliers par un programme.* Dans le programme suivant, les couleurs sont les nombres de $0$ à $a - 1$. L'instruction `product(range(a), repeat=p)` parcourt toutes les rangées, et `x[k:] + x[:k]` est la rangée `x` décalée de `k`. L'ensemble `vues` contient les rangées des familles déjà rencontrées.])[#ubu-item(numbering("a)", 1), w: "a)", tete: [Compléter les pointillés. Exécuter `colliers(5, 3)` et comparer avec la question 3) b).])[#ubu-code(```
  from itertools import product
  
  def colliers(p, a):
      vues = set()
      total = 0
      for x in product(range(a), repeat=p):
          if x not in vues:
              total = ............
              for k in range(p):
                  vues.add(x[k:] + x[:k])
      return total
  
  print(colliers(5, 3))
  ```)]
  #ubu-item(numbering("a)", 2), w: "a)")[Exécuter `colliers(4, 2)`. Pourquoi la formule de la question 3) b) ne donne-t-elle pas ce nombre ?]]

]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[8]],
    [#text(weight: "bold")[Le petit théorème de Fermat par des colliers de perles \[autonomous\]]],
    []
  )
]
#block(width: 100%, inset: 0pt, above: 0.5em)[
  #show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")
  #let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }
  #let ubu-item(num, body, w: "a)", tete: none) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let ligne(x) = [#h(-n)#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }
  #let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }
  #let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }
  #let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }
  // ubumark: fin de l’en-tête
  #block(sticky: true, above: 0pt, below: 0pt)
  #v(0pt, weak: true)
  On prend un nombre premier $p$ et un entier $a gt.eq.slant 1$. On va démontrer que $p$ divise toujours $a^p-a$ en comptant des colliers de perles : c'est le *petit théorème de Fermat*.
  
  *Les rangées et les familles.* On dispose de perles de $a$ couleurs, en quantité illimitée. Une *rangée* de $p$ perles est un $p$-uplet de couleurs. Chaque couleur est notée par une lettre : BBO désigne deux perles bleues suivies d'une perle orange. *Décaler* une rangée de $1$, c'est faire passer sa première perle à la fin ; décaler de $k$, c'est recommencer $k$ fois. Décaler de $p$ redonne la rangée de départ. La *famille* d'une rangée est l'ensemble des rangées que l'on obtient en la décalant. Par exemple, la famille de BBO est formée de BBO, BOB et OBB.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  *Les colliers.* On ferme une rangée pour former un collier. Deux rangées donnent le même collier, à une rotation près, quand elles sont dans la même famille. Sur la figure, on lit BBOBO dans le sens des aiguilles d'une montre à partir de la perle du haut, et BOBOB à partir de la suivante.
  ]
  
  #import "@preview/cetz:0.3.0"
  
  #align(center)[
  #cetz.canvas({
    import cetz.draw: *
    scale(x: 1.4773, y: 1.4773)
    rect((-2.2, -1.9), (2.2, 2.2), stroke: none)
    content((-2.2, 2.2), anchor: "north-west", box(width: 6.5cm, height: 6.057cm, clip: true, place(top + left, dx: -1cm, dy: -1cm, cetz.canvas({
      import cetz.draw: *
      scale(x: 1.4773, y: 1.4773)
      rect((-2.877, -2.577), (2.877, 2.877), stroke: none)
      // element seg_3
      line((0.291, 1.288), (1.135, 0.675), stroke: rgb("#6c727e") + 2pt)
      // element seg_6
      line((1.315, 0.121), (0.993, -0.871), stroke: rgb("#6c727e") + 2pt)
      // element seg_9
      line((0.522, -1.214), (-0.522, -1.214), stroke: rgb("#6c727e") + 2pt)
      // element seg_12
      line((-0.993, -0.871), (-1.315, 0.121), stroke: rgb("#6c727e") + 2pt)
      // element seg_15
      line((-1.135, 0.675), (-0.291, 1.288), stroke: rgb("#6c727e") + 2pt)
      // element circ_17
      circle((0, 1.5), radius: 0.36, stroke: rgb("#2563eb") + 3pt, fill: none)
      // element circ_20
      circle((1.427, 0.464), radius: 0.36, stroke: rgb("#2563eb") + 3pt, fill: none)
      // element circ_23
      circle((0.882, -1.214), radius: 0.36, stroke: rgb("#b65a00") + 3pt, fill: none)
      // element circ_26
      circle((-0.882, -1.214), radius: 0.36, stroke: rgb("#2563eb") + 3pt, fill: none)
      // element circ_29
      circle((-1.427, 0.464), radius: 0.36, stroke: rgb("#b65a00") + 3pt, fill: none)
      // element txt_18
      // element txt_21
      // element txt_24
      // element txt_27
      // element txt_30
    }))))
    content((0, 1.5), text(size: 9pt, fill: rgb("#2563eb"), "B"))
    content((1.427, 0.464), text(size: 9pt, fill: rgb("#2563eb"), "B"))
    content((0.882, -1.214), text(size: 9pt, fill: rgb("#b65a00"), "O"))
    content((-0.882, -1.214), text(size: 9pt, fill: rgb("#2563eb"), "B"))
    content((-1.427, 0.464), text(size: 9pt, fill: rgb("#b65a00"), "O"))
  })
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)")[*La taille des familles.* Pour des rangées de $4$ perles, comparer la famille de BBOO et celle de BOBO. On suppose maintenant que $p$ est premier. Démontrer qu'une rangée dont les perles ne sont pas toutes de la même couleur a une famille d'exactement $p$ rangées. On pourra noter $s$ le plus petit entier, compris entre $1$ et $p$, tel que le décalage de $s$ redonne la rangée, et écrire la division euclidienne de $p$ par $s$.]
  #ubu-item(numbering("1)", 2), w: "1)")[*Le théorème et les colliers.* En déduire que, si $p$ est premier, alors $p$ divise $a^p-a$. Exprimer en fonction de $a$ et de $p$ le nombre de colliers différents, à une rotation près. Combien peut-on fabriquer de colliers de $5$ perles avec $3$ couleurs ?]
  #ubu-item(numbering("1)", 3), w: "1)")[*Un test pour les nombres premiers.* Montrer que $9$ n'est pas premier en calculant seulement le reste de la division de $2^9-2$ par $9$. Un élève propose : « Si $n$ divise $2^n-2$, alors $n$ est premier. » En Python, `pow(2, n, n)` renvoie le reste de la division euclidienne de $2^n$ par $n$. Tester sa proposition avec $n=341=11 times 31$, puis conclure.]

]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[9]],
    [#text(weight: "bold")[Six personnes : trois amis ou trois inconnus \[guided\]]],
    []
  )
]
#block(width: 100%, inset: 0pt, above: 0.5em)[
  #show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")
  #let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }
  #let ubu-item(num, body, w: "a)", tete: none) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let ligne(x) = [#h(-n)#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }
  #let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }
  #let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }
  #let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }
  // ubumark: fin de l’en-tête
  #block(sticky: true, above: 0pt, below: 0pt)
  #v(0pt, weak: true)
  On réunit six personnes au hasard. Deux personnes sont soit amies, soit inconnues l'une de l'autre. Peut-on être sûr qu'il y a parmi elles trois personnes toutes amies entre elles, ou trois personnes toutes inconnues entre elles ?
  
  *Le dessin.* On représente chaque personne par un point, et on relie tous les points deux à deux : en bleu et en trait plein si les deux personnes sont amies, en orange et en pointillés si elles sont inconnues. Trois points forment un triangle. Un triangle est *uni* si ses trois côtés sont de la même couleur. La question devient : y a-t-il toujours un triangle uni ?
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  *Le principe des tiroirs.* On range des objets dans des tiroirs. Si $5$ objets sont rangés dans $2$ tiroirs, l'un des tiroirs en contient au moins $3$ : sinon, chacun en contiendrait au plus $2$, ce qui ferait au plus $4$ objets. Ici, les objets seront des traits et les tiroirs des couleurs.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)", tete: [*Avec six personnes.* On choisit l'une des six personnes et on l'appelle A.])[#ubu-item(numbering("a)", 1), w: "a)")[Combien de traits partent de A ? Montrer qu'au moins trois de ces traits sont de la même couleur.]
  #ubu-item(numbering("a)", 2), w: "a)")[On suppose que trois de ces traits sont bleus et relient A à trois personnes X, Y et Z. Que se passe-t-il si l'un des trois traits du triangle XYZ est bleu ? et si aucun n'est bleu ?]
  #ubu-item(numbering("a)", 3), w: "a)")[Conclure pour six personnes, sans oublier l'autre couleur.]]
  #ubu-item(numbering("1)", 2), w: "1)")[*Avec cinq personnes.* Placer cinq points aux sommets d'un pentagone régulier. Colorier les $5$ côtés en bleu et les $5$ diagonales en orange. Montrer qu'aucun triangle n'est uni. Le résultat de la question 1) est-il encore vrai avec cinq personnes ?]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 3), w: "1)", tete: [*Compter mieux.* On revient à six personnes. On va montrer qu'il y a toujours au moins *deux* triangles unis. On appelle *angle bicolore* deux traits de couleurs différentes qui partent d'un même point.])[#ubu-item(numbering("a)", 1), w: "a)")[Combien y a-t-il de triangles en tout ? Combien d'angles bicolores contient un triangle uni ? un triangle qui n'est pas uni ?]
  #ubu-item(numbering("a)", 2), w: "a)")[De l'un des points partent $b$ traits bleus et $5 - b$ traits orange. Montrer qu'il y a $b ( 5 - b )$ angles bicolores en ce point, et que ce nombre est inférieur ou égal à $6$.]
  #ubu-item(numbering("a)", 3), w: "a)")[En déduire qu'il y a au plus $36$ angles bicolores en tout, puis au plus $18$ triangles qui ne sont pas unis. Conclure.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 4), w: "a)", tete: [Combien y a-t-il de façons de colorier les traits qui relient six points ? Le programme suivant les essaie toutes et cherche le plus petit nombre de triangles unis. Les couleurs sont codées $0$ et $1$, les personnes sont numérotées de $0$ à $5$, et `lien[i, j]` est la couleur du trait entre `i` et `j`. Compléter les pointillés, puis exécuter le programme.])[#ubu-code(```
  from itertools import combinations
  from itertools import product
  
  traits = list(combinations(range(6), 2))
  triangles = list(combinations(range(6), 3))
  minimum = 20
  for couleurs in product([0, 1], repeat=15):
      lien = dict(zip(traits, couleurs))
      unis = 0
      for i, j, k in triangles:
          x = lien[i, j]
          y = lien[i, k]
          z = ............
          if x == y and y == z:
              unis = unis + 1
      if unis < minimum:
          minimum = ......
  print(minimum)
  ```)]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 4), w: "1)", tete: [*Avec dix personnes.* On veut montrer que, parmi dix personnes, il y a toujours trois personnes amies deux à deux, ou *quatre* personnes inconnues deux à deux. On choisit une personne A.])[#ubu-item(numbering("a)", 1), w: "a)")[Montrer que A a au moins $4$ amis parmi les autres, ou au moins $6$ inconnus.]
  #ubu-item(numbering("a)", 2), w: "a)")[On suppose que A a quatre amis. Conclure dans ce cas, selon que deux de ces quatre personnes sont amies ou non.]
  #ubu-item(numbering("a)", 3), w: "a)")[On suppose que A a six inconnus. Conclure à l'aide de la question 1).]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 5), w: "1)", tete: [*Trois sortes de liens.* Dix-sept personnes sont réunies. Deux personnes sont amies, collègues ou inconnues : on utilise maintenant trois couleurs, par exemple bleu, orange et gris.])[#ubu-item(numbering("a)", 1), w: "a)")[On choisit une personne A. Montrer que $6$ au moins des traits qui partent de A sont de la même couleur.]
  #ubu-item(numbering("a)", 2), w: "a)")[En étudiant les traits qui relient ces six personnes entre elles, montrer qu'il y a toujours un triangle uni.]]
  #ubu-item(numbering("1)", 6), w: "1)")[*Prouver grâce au hasard.* On cherche maintenant à éviter les groupes unis. Existe-t-il une assemblée de $100$ personnes qui ne contient ni $10$ personnes amies deux à deux, ni $10$ personnes inconnues deux à deux ? Pour chaque paire de personnes, on tire la couleur du trait à pile ou face, avec une pièce équilibrée et des lancers indépendants. Un groupe de $10$ personnes est *uni* si tous les traits qui relient ces personnes sont de la même couleur.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  #emph[Un outil.]; Pour deux évènements $E$ et $F$, $P(E union F)=P(E)+P(F)-P(E sect F)$, donc $P(E union F) lt.eq.slant P(E)+P(F)$. En ajoutant les évènements un par un, on obtient la même chose pour plusieurs évènements : la probabilité que l'un au moins se réalise est inférieure ou égale à la somme de leurs probabilités.
  ]
  
  #ubu-item(numbering("a)", 1), w: "a)")[On choisit un groupe de $10$ personnes. Combien de traits relient ces personnes entre elles ? Montrer que la probabilité que ce groupe soit uni est $display(frac(1, 2^(44)))$.]
  #ubu-item(numbering("a)", 2), w: "a)")[On donne $binom(100, 10)=17 thin 310 thin 309 thin 456 thin 440$. Montrer que la probabilité qu'un groupe au moins soit uni est inférieure à $0","99$.]
  #ubu-item(numbering("a)", 3), w: "a)")[En déduire que l'assemblée cherchée existe. A-t-on trouvé un exemple ?]]

]


#place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
#block(width: 100%, inset: 0pt, sticky: true, below: 0.3em)[
  #grid(
    columns: (auto, 1fr, auto),
    column-gutter: 0.5em,
    align: horizon,
    box(fill: rgb("#e8590c"), radius: 3pt, inset: (x: 6pt, y: 3pt))[#text(fill: white, weight: "bold")[10]],
    [#text(weight: "bold")[Six personnes : trois amis ou trois inconnus \[autonomous\]]],
    []
  )
]
#block(width: 100%, inset: 0pt, above: 0.5em)[
  #show math.equation.where(block: false): set text(top-edge: "bounds", bottom-edge: "bounds")
  #let ubu-colle() = { let m = query(selector(<ubu-coupure>).before(here())); if m.len() == 0 { return true }; let d = m.last(); let w = if page.flipped { page.height } else { page.width }; type(w) != length or d.location().position().x + 2 * d.value > w }
  #let ubu-item(num, body, w: "a)", tete: none) = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; let ligne(x) = [#h(-n)#box(width: n - 0.5em, align(end, num))#h(0.5em)#x]; pad(left: n, if tete == none { ligne(body) } else { block(sticky: ubu-colle(), ligne(tete)); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-item-bloc(num, body, w: "a)") = { block(sticky: true, above: 1.5em, below: 0pt); v(0pt, weak: true); context { let n = measure(w).width + 0.5em; pad(left: n, { block(sticky: true, above: 0pt, below: 0pt, place(top + left, dx: -n, box(width: n - 0.5em, align(end, num)))); v(0pt, weak: true); body }) }; v(0pt, weak: true); block(above: 0pt, below: 1.5em) }
  #let ubu-replie(ligne, cols) = { let c = ligne.clusters(); let n = c.position(x => x != " "); let retrait = calc.min(n + 2, calc.quo(cols, 2)); let bornes = (); let i = 0; let place = cols; let mini = n; while c.len() - i > place { let k = place; while k > mini and c.at(i + k) != " " and c.at(i + k - 1) != " " { k -= 1 }; if k <= mini { k = place }; let fin = i + k; while fin > i and c.at(fin - 1) == " " { fin -= 1 }; bornes.push((i, fin)); i += k; while i < c.len() and c.at(i) == " " { i += 1 }; place = cols - retrait - 2; mini = 0 }; if i < c.len() { bornes.push((i, c.len())) }; (retrait, bornes) }
  #let ubu-plages(corps) = if corps.has("text") { ((corps.text, x => x),) } else if corps.has("children") { corps.children.map(ubu-plages).sum(default: ()) } else if corps.has("child") { let (f, styles) = (corps.func(), corps.styles); ubu-plages(corps.child).map(((t, g)) => (t, x => f(g(x), styles))) } else { () }
  #let ubu-tranche(plages, a, b) = { let i = 0; for (t, g) in plages { let c = t.clusters(); let (d, f) = (calc.max(a - i, 0), calc.min(b - i, c.len())); if d < f { g(c.slice(d, f).join()) }; i += c.len() } }
  #let ubu-code(it) = { show raw.line: l => if l.text.trim() == "" or l.text.len() > 4000 { l } else { box(layout(t => { if t.width.pt().is-infinite() { l } else { let cols = calc.max(8, calc.floor(t.width / measure("0" * 100).width * 100 + 0.001)); if l.text.clusters().len() <= cols { l } else { let plages = ubu-plages(l.body); if plages.map(p => p.at(0)).join() != l.text or plages.map(p => p.at(0).clusters().len()).sum() != l.text.clusters().len() { plages = ((l.text, x => x),) }; let (retrait, bornes) = ubu-replie(l.text, cols); if bornes.len() > 30 { l } else { bornes.map(((a, b)) => ubu-tranche(plages, a, b)).join([#linebreak()#(" " * retrait)#text(fill: luma(110))[↪]#(" ")]) } } } })) }; it }
  // ubumark: fin de l’en-tête
  #block(sticky: true, above: 0pt, below: 0pt)
  #v(0pt, weak: true)
  On réunit six personnes. Deux personnes sont soit amies, soit inconnues l'une de l'autre. Peut-on être sûr qu'il y a parmi elles trois personnes amies deux à deux, ou trois personnes inconnues deux à deux ?
  
  *Le dessin.* On représente chaque personne par un point, et on relie tous les points deux à deux : en bleu et en trait plein si les deux personnes sont amies, en orange et en pointillés si elles sont inconnues. Un groupe de personnes est *uni* si tous les traits qui les relient sont de la même couleur. On cherche donc un groupe uni de trois personnes.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  *Le principe des tiroirs.* On range des objets dans des tiroirs. Si $5$ objets sont rangés dans $2$ tiroirs, l'un des tiroirs en contient au moins $3$ : sinon, chacun en contiendrait au plus $2$, ce qui ferait au plus $4$ objets. Ici, les objets seront les traits qui partent d'une même personne, et les tiroirs les deux couleurs.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)")[*Six personnes.* Démontrer que, parmi six personnes, il y a toujours un groupe uni de trois personnes. On pourra choisir une personne et étudier les traits qui en partent.]
  #ubu-item(numbering("1)", 2), w: "1)")[*Cinq personnes.* Trouver un coloriage pour cinq personnes où aucun groupe de trois personnes n'est uni. On pourra placer les points aux sommets d'un pentagone.]
  #ubu-item(numbering("1)", 3), w: "1)")[*Dix personnes.* Démontrer que, parmi dix personnes, il y a toujours trois personnes amies deux à deux, ou *quatre* personnes inconnues deux à deux. On pourra montrer que chaque personne a au moins $4$ amis ou au moins $6$ inconnus parmi les autres.]
  #ubu-item(numbering("1)", 4), w: "1)")[*Prouver grâce au hasard.* On cherche maintenant une assemblée de $100$ personnes où aucun groupe de $10$ personnes n'est uni. Pour chaque paire de personnes, on tire la couleur du trait à pile ou face, avec une pièce équilibrée et des lancers indépendants.
  
  #emph[Un outil.]; Pour deux évènements $E$ et $F$, $P(E union F)=P(E)+P(F)-P(E sect F)$, donc $P(E union F) lt.eq.slant P(E)+P(F)$. En ajoutant les évènements un par un, on obtient que la probabilité que l'un au moins de plusieurs évènements se réalise est inférieure ou égale à la somme de leurs probabilités. Par exemple, si trois évènements ont chacun une probabilité de $0","2$, l'un au moins se réalise avec une probabilité d'au plus $0","6$.
  
  Calculer la probabilité qu'un groupe donné de $10$ personnes soit uni. On donne $binom(100, 10)=17 thin 310 thin 309 thin 456 thin 440$. En déduire qu'une telle assemblée existe. A-t-on trouvé un exemple ?]

]



