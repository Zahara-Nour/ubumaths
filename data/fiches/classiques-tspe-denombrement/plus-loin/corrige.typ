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

// Corrigé (numéros sur carré ambre)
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
#[
// <polices-du-corrige>
#set text(font: "Shantell Sans", weight: "light")
#show math.equation: set text(font: "Chiphre Math")
// </polices-du-corrige>
#block(width: 100%, fill: rgb("#f0f0f0"), inset: 10pt, radius: 4pt, above: 0.5em)[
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
  #context block(width: 100%, sticky: ubu-colle())[
  Compter directement les coupes est difficile, car les répétitions gênent. L'idée est de coder chaque coupe par un mot de deux lettres différentes : compter ces mots revient à choisir des places.
  ]
  
  #ubu-item-bloc(numbering("1)", 1), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)")[Un triplet de parfums est un $3$-uplet d'éléments d'un ensemble à $5$ éléments. D'après le principe multiplicatif, il y en a $5^3=125$.]
  #ubu-item(numbering("a)", 2), w: "a)")[Son résultat est $display(frac(125, 3!))=display(frac(125, 6)) approx 20","83$. *Un nombre de coupes est un entier* : ce résultat est donc faux.]
  #ubu-item(numbering("a)", 3), w: "a)")[Pour les parfums $1$, $2$ et $3$, on compte les permutations de trois parfums distincts : $3! =6$* triplets*. Pour deux boules du parfum $1$ et une du parfum $2$, on choisit seulement la place du parfum $2$ : $3$* triplets*. Pour trois boules du parfum $1$ : $1$* seul triplet*.
  
  Diviser par $6$ serait juste si chaque coupe provenait de $6$ triplets. *Ce n'est pas le cas des coupes où un parfum est répété.*]]
  #ubu-item-bloc(numbering("1)", 2), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)")[Le mot BEBEBBE commence par une barre : aucune boule du parfum $1$. On lit ensuite une boule du parfum $2$, une du parfum $3$, aucune du parfum $4$, une du parfum $5$. C'est la coupe *« parfums *$2$*, *$3$* et *$5$* »*.
  
  Pour trois boules du parfum $4$, on passe trois bacs, on prend trois boules, puis on passe au dernier bac : *BBBEEEB*.]
  #ubu-item(numbering("a)", 2), w: "a)")[Une coupe est connue dès que l'on connaît le nombre de boules de chaque parfum. Ces cinq nombres donnent un mot et un seul : on écrit autant de E que de boules du parfum $1$, une barre, puis de même pour les parfums suivants. Ce mot contient $3$ lettres E et $4$ lettres B.
  
  Réciproquement, dans un tel mot, les $4$ barres délimitent $5$ zones, une par parfum. Le nombre de E de chaque zone donne la coupe. La correspondance fonctionne donc dans les deux sens : il y a autant de coupes que de mots.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Un tel mot a $7$ lettres. Il est déterminé par les places de ses $3$ lettres E, c'est-à-dire par une combinaison de $3$ places parmi $7$ :
  ]
  
  $ binom(7, 3)=frac(7 times 6 times 5, 3 times 2 times 1)=35 $
  
  *On peut commander *$35$* coupes différentes.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 3), w: "a)", tete: [On sépare trois cas disjoints. D'après le principe additif, on ajoute les trois nombres : $10+20+5=35$. On retrouve bien le résultat.])[#ubu-item([•], w: "•")[Trois parfums différents : une combinaison de $3$ parfums parmi $5$, soit $binom(5, 3)=10$ coupes.]
  #ubu-item([•], w: "•")[Exactement deux parfums : on choisit celui qui est pris deux fois ($5$ choix), puis l'autre ($4$ choix), soit $20$ coupes.]
  #ubu-item([•], w: "•")[Un seul parfum : $5$ coupes.]]]
  #ubu-item-bloc(numbering("1)", 3), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)")[On écrit une lettre E par objet, donc $k$ lettres E. Pour séparer $n$ sortes, il faut $n - 1$ barres. Le mot a donc $n + k - 1$ lettres.
  
  Comme à la question 2) b), les choix correspondent exactement à ces mots, et chaque mot est déterminé par les places de ses $k$ lettres E parmi les $n + k - 1$ places. *Le nombre de choix est *$binom(n+k-1, k)$*.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [Un domino est un choix de $k = 2$ nombres parmi $n = 7$ (les nombres de $0$ à $6$), répétitions permises, sans ordre. Il y en a :])[$ binom(8, 2)=frac(8 times 7, 2)=28 $
  
  *Le jeu contient *$28$* dominos.*]
  #ubu-item(numbering("a)", 3), w: "a)")[Les bonbons sont identiques : une distribution est connue dès que l'on sait combien chaque enfant en reçoit. Ces quatre nombres sont des entiers naturels dont la somme est $10$. Réciproquement, chaque solution $(x_1 thin ;x_2 thin ;x_3 thin ;x_4)$ décrit une distribution. Il y a donc autant de distributions que de solutions.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Chaque bonbon « choisit » un enfant : on fait $k = 10$ choix parmi $n = 4$ enfants, avec répétition et sans ordre. Le nombre de distributions est :
  ]
  
  $ binom(13, 10)=binom(13, 3)=frac(13 times 12 times 11, 6)=286 $
  
  *Il y a *$286$* distributions.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 4), w: "a)", tete: [On donne d'abord un bonbon à chaque enfant : il n'y a qu'une façon de le faire, puisque les bonbons sont identiques. Il reste $6$ bonbons à distribuer librement à $4$ enfants. Avec $n = 4$ et $k = 6$ :])[$ binom(9, 6)=binom(9, 3)=frac(9 times 8 times 7, 6)=84 $
  
  *Il y a *$84$* distributions où chaque enfant reçoit au moins un bonbon.*]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item-bloc(numbering("1)", 4), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", tete: [Un résultat est un choix de $k = 3$ nombres parmi $n = 6$, répétitions permises, sans ordre. Il y en a :])[$ binom(8, 3)=frac(8 times 7 times 6, 6)=56 $]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [Avec trois couleurs, l'univers est l'ensemble des triplets de nombres de $1$ à $6$ : il y en a $6^3=216$*, équiprobables*, car les dés sont équilibrés et indépendants. On compte les triplets favorables.])[#ubu-item([•], w: "•")[Trois $1$ : un seul triplet, donc une probabilité de $display(frac(1, 216))$.]
  #ubu-item([•], w: "•")[Deux $1$ et un $2$ : le $2$ peut être sur l'un des trois dés, donc $display(frac(3, 216))=display(frac(1, 72))$.]
  #ubu-item([•], w: "•")[Un $1$, un $2$ et un $3$ : $3! =6$ triplets, donc $display(frac(6, 216))=display(frac(1, 36))$.]]
  #ubu-item(numbering("a)", 3), w: "a)")[Il y a bien $56$ résultats, mais *ils ne sont pas équiprobables* : on vient de voir que « $1$, $2$, $3$ » est six fois plus probable que « $1$, $1$, $1$ ». On ne divise par le nombre de résultats que s'ils ont tous la même probabilité. Les combinaisons avec répétition comptent des résultats ; elles ne donnent pas directement des probabilités.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item-bloc(numbering("1)", 5), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", tete: [On ajoute $0$, $1$ et $2$ :])[#ubu-item([•], w: "•")[$(1 thin ;1 thin ;3)$ donne $(1 thin ;2 thin ;5)$ ;]
  #ubu-item([•], w: "•")[$(2 thin ;4 thin ;4)$ donne $(2 thin ;5 thin ;6)$ ;]
  #ubu-item([•], w: "•")[$(5 thin ;5 thin ;5)$ donne $(5 thin ;6 thin ;7)$.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [Pour $i$ de $1$ à $k - 1$ :])[#align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$b_(i+1)-b_i$], [$=$], [$(a_(i+1)+i)-(a_i+i-1)$], [],
    [], [$=$], [$a_(i+1)-a_i+1$], []
  )]
  
  Comme $a_(i+1) gt.eq.slant a_i$, cette différence est supérieure ou égale à $1$ : *les nombres *$b_i$* sont rangés dans l'ordre strictement croissant*.
  
  Le plus petit est $b_1=a_1 gt.eq.slant 1$. Le plus grand est $b_k=a_k+k-1 lt.eq.slant n+k-1$. *Ils sont donc tous compris entre *$1$* et *$n + k - 1$*.*]
  #ubu-item(numbering("a)", 3), w: "a)")[Si une telle liste existe, elle vérifie $a_i=b_i-i+1$ pour tout $i$ : il y en a donc au plus une. Vérifions que cette formule convient.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Les $b_i$ sont des entiers et $b_(i+1)>b_i$, donc $b_(i+1) gt.eq.slant b_i+1$. Alors :
  ]
  
  $ a_(i+1)-a_i=b_(i+1)-b_i-1 gt.eq.slant 0 $
  
  Les $a_i$ sont donc rangés dans l'ordre croissant. De plus, $a_1=b_1 gt.eq.slant 1$ et $a_k=b_k-k+1 lt.eq.slant n$ : tous les $a_i$ sont compris entre $1$ et $n$.
  
  Il y a donc autant de choix de $k$ objets que de listes strictement croissantes de $k$ entiers compris entre $1$ et $n + k - 1$. Une telle liste revient à choisir $k$ entiers distincts parmi $n + k - 1$, sans ordre, puisqu'il n'y a qu'une façon de les ranger. *On retrouve *$binom(n+k-1, k)$*.*]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item-bloc(numbering("1)", 6), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", tete: [Le deuxième numéro est au moins égal au premier, et le troisième au moins égal au deuxième.])[#ubu-code(```
  total = 0
  for p1 in range(1, 6):
      for p2 in range(p1, 6):
          for p3 in range(p2, 6):
              total = total + 1
  print(total)
  ```)
  
  Le programme affiche $35$ : c'est le nombre de coupes trouvé à la question 2).]
  #ubu-item(numbering("a)", 2), w: "a)")[Un dé donne un nombre de $1$ à $6$ : on remplace les trois `6` par `7`, car `range(1, 7)` s'arrête à $6$. Le programme affiche alors $56$.]]
]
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
#[
// <polices-du-corrige>
#set text(font: "Shantell Sans", weight: "light")
#show math.equation: set text(font: "Chiphre Math")
// </polices-du-corrige>
#block(width: 100%, fill: rgb("#f0f0f0"), inset: 10pt, radius: 4pt, above: 0.5em)[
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
  #context block(width: 100%, sticky: ubu-colle())[
  Chaque choix se code par un mot formé d'étoiles et de barres. Compter ces mots revient à choisir la place des étoiles.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)")[*L'erreur.* Le calcul de l'élève donne $display(frac(125, 6)) approx 20","83$, qui n'est pas un entier : c'est impossible. Diviser par $3! =6$ serait juste si chaque coupe provenait de $6$ triplets. C'est vrai pour trois parfums différents. Mais une coupe avec deux boules d'un parfum et une d'un autre provient de $3$ triplets seulement (on choisit la place de la boule isolée), et une coupe d'un seul parfum provient d'un seul triplet.
  
  *Les *$35$* coupes.* Une coupe est connue dès que l'on connaît le nombre de boules de chaque parfum. Elle donne donc un mot et un seul, avec $3$ lettres E et $4$ lettres B, car il faut $4$ barres pour séparer $5$ parfums. Réciproquement, dans un tel mot, les barres délimitent $5$ zones, et le nombre de E de chaque zone donne la coupe. Il y a donc autant de coupes que de mots.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Un mot de $7$ lettres est déterminé par les places de ses $3$ lettres E, c'est-à-dire par une combinaison de $3$ places parmi $7$ :
  ]
  
  $ binom(7, 3)=frac(7 times 6 times 5, 6)=35 $
  
  *Il y a *$35$* coupes.* Contrôle : $binom(5, 3)=10$ coupes à trois parfums, $5 times 4=20$ à deux parfums et $5$ à un seul parfum, soit bien $35$ au total.
  
  *Le cas général.* Pour choisir $k$ objets parmi $n$ sortes, on écrit une étoile par objet, donc $k$ lettres E, et une barre entre deux sortes voisines, donc $n - 1$ lettres B. Pour la même raison, les choix correspondent exactement aux mots de $n + k - 1$ lettres qui contiennent $k$ lettres E. On choisit les $k$ places des E parmi les $n + k - 1$ places. *Il y a *$binom(n+k-1, k)$* choix.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 2), w: "1)", tete: [Les bonbons sont identiques : une distribution est connue dès que l'on sait combien chaque enfant en reçoit. Chaque bonbon « choisit » un enfant, avec répétition et sans ordre : $n = 4$ et $k = 10$.])[$ binom(13, 10)=binom(13, 3)=frac(13 times 12 times 11, 6)=286 $
  
  *Il y a *$286$* distributions.*
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Si chaque enfant doit recevoir au moins un bonbon, on en donne d'abord un à chacun, ce qui se fait d'une seule façon. Il reste $6$ bonbons à distribuer librement : $n = 4$ et $k = 6$.
  ]
  
  $ binom(9, 6)=binom(9, 3)=frac(9 times 8 times 7, 6)=84 $
  
  *Il y en a alors *$84$*.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 3), w: "1)", tete: [Un résultat est un choix de $k = 3$ nombres parmi $n = 6$, avec répétition et sans ordre. Il y en a :])[$ binom(8, 3)=frac(8 times 7 times 6, 6)=56 $
  
  *Il y a *$56$* résultats possibles, mais ils ne sont pas équiprobables* : l'élève n'a donc pas le droit de diviser $1$ par $56$.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Pour retrouver l'équiprobabilité, on imagine que les dés sont de trois couleurs différentes. L'univers est l'ensemble des $6^3=216$ triplets de nombres de $1$ à $6$, équiprobables, car les dés sont équilibrés et indépendants. Obtenir un $1$, un $2$ et un $3$ correspond aux $3! =6$ permutations de ces trois nombres :
  ]
  
  $ frac(6, 216)=frac(1, 36) $
  
  *La probabilité est *$display(frac(1, 36))$*.* Obtenir trois $1$ ne correspond qu'à un seul triplet, donc à la probabilité $display(frac(1, 216))$ : *c'est six fois moins probable*.]
]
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
#[
// <polices-du-corrige>
#set text(font: "Shantell Sans", weight: "light")
#show math.equation: set text(font: "Chiphre Math")
// </polices-du-corrige>
#block(width: 100%, fill: rgb("#f0f0f0"), inset: 10pt, radius: 4pt, above: 0.5em)[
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
  #context block(width: 100%, sticky: ubu-colle())[
  On compte tout, puis on corrige ce qui a été compté trop de fois, puis on corrige la correction, et ainsi de suite. La formule du crible dit que ces corrections finissent par tomber juste.
  ]
  
  #ubu-item-bloc(numbering("1)", 1), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)")[Dans la somme $|A|+|B|$, un élément qui appartient à un seul des deux ensembles est compté une fois. Un élément de $A sect B$ est compté deux fois. En retranchant $|A sect B|$, chaque élément de la réunion est compté exactement une fois : $|A union B|=|A|+|B|-|A sect B|$.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [On applique la formule aux deux ensembles $A union B$ et $C$ :])[#align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$|A union B union C|$], [$=$], [$|A union B|+|C|$], [],
    [], [], [$-|(A union B) sect C|$], []
  )]
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  L'ensemble $(A union B) sect C$ est la réunion de $A sect C$ et de $B sect C$. L'intersection de ces deux ensembles est $A sect B sect C$. Donc :
  ]
  
  #align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$|(A union B) sect C|$], [$=$], [$|A sect C|+|B sect C|$], [],
    [], [], [$-|A sect B sect C|$], []
  )]
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  On remplace, avec $|A union B|=|A|+|B|-|A sect B|$. Retrancher la dernière égalité change ses signes :
  ]
  
  #align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$|A union B union C|$], [$=$], [$|A|+|B|+|C|$], [],
    [], [], [$-|A sect B|-|A sect C|-|B sect C|$], [],
    [], [], [$+|A sect B sect C|$], []
  )]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 3), w: "a)", tete: [Le nombre de multiples de $2$ de $1$ à $1 thin 000$ est la partie entière de $display(frac(1 thin 000, 2))$. On procède de même pour les autres.])[#table(
    columns: 4,
    align: (left, left, left, left),
    table.header([*Multiples de*], [*$2$*], [*$3$*], [*$5$*]),
    [Nombre], [$500$], [$333$], [$200$]
  )
  
  #table(
    columns: 5,
    align: (left, left, left, left, left),
    table.header([*Multiples de*], [*$6$*], [*$10$*], [*$15$*], [*$30$*]),
    [Nombre], [$166$], [$100$], [$66$], [$33$]
  )
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  La formule donne :
  ]
  
  #align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$|A union B union C|$], [$=$], [$500+333+200$], [],
    [], [], [$-166-100-66+33$], [],
    [], [$=$], [$734$], []
  )]
  
  $734$* entiers sont multiples de *$2$*, de *$3$* ou de *$5$*.* Il en reste $1 thin 000-734=266$ : $266$* entiers ne sont multiples d'aucun des trois.*]]
  #ubu-item-bloc(numbering("1)", 2), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)")[L'élément $x$ appartient à $3$ ensembles, donc il est compté $3$ fois dans les ensembles seuls. Il appartient à une intersection de deux ensembles quand ces deux ensembles sont choisis parmi ces $3$ : cela fait $binom(3, 2)=3$ intersections. Il appartient à une seule intersection de trois ensembles, et à aucune intersection de quatre ensembles ou plus.
  
  Le bilan est $3 - 3 + 1 = 1$ : $x$* est compté exactement une fois*.]
  #ubu-item(numbering("a)", 2), w: "a)")[L'élément $x$ appartient à l'intersection de $k$ ensembles si, et seulement si, ces $k$ ensembles sont choisis parmi les $r$ qui le contiennent. Il y a donc $binom(r, k)$ intersections de $k$ ensembles qui contiennent $x$, et aucune si $k > r$. La formule ajoute ces nombres quand $k$ est impair et les retranche quand $k$ est pair. *Le bilan est bien *$binom(r, 1)-binom(r, 2)+binom(r, 3)-...plus.minus binom(r, r)$*.*]
  #ubu-item(numbering("a)", 3), w: "a)")[Changer la présence de $s$ augmente ou diminue le nombre d'éléments de $1$. Une partie de cardinal pair est donc associée à une partie de cardinal impair, et inversement.
  
  De plus, si l'on change deux fois la présence de $s$, on revient à la partie de départ. Les parties sont donc groupées par paires, formées chacune d'une partie de cardinal pair et d'une partie de cardinal impair. *Il y a autant de parties de cardinal pair que de parties de cardinal impair.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 4), w: "a)", tete: [L'ensemble $S$ a $binom(r, k)$ parties à $k$ éléments. D'après la question 2) c), la somme de ces nombres pour $k$ pair est égale à leur somme pour $k$ impair :])[$ binom(r, 0)+binom(r, 2)+...=binom(r, 1)+binom(r, 3)+... $
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  On fait passer à droite tous les termes de gauche, sauf le premier :
  ]
  
  $ binom(r, 0)=binom(r, 1)-binom(r, 2)+binom(r, 3)-...plus.minus binom(r, r) $
  
  Or $binom(r, 0)=1$ : $x$* est compté exactement une fois*.
  
  Ce résultat est vrai pour chaque élément de la réunion. Un élément qui n'est dans aucun des ensembles n'est jamais compté. *Le total est donc le nombre d'éléments de la réunion : la formule du crible est démontrée.*]]
  #ubu-item-bloc(numbering("1)", 3), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)")[Pour chacun des $5$ cadeaux, on choisit l'enfant qui le reçoit. Une distribution est un $5$-uplet d'éléments d'un ensemble à $3$ éléments : il y en a $3^5=243$.]
  #ubu-item(numbering("a)", 2), w: "a)")[Si l'enfant $1$ ne reçoit rien, chaque cadeau va à l'un des $2$ autres : $|A_1|=2^5=32$. Si les enfants $1$ et $2$ ne reçoivent rien, tous les cadeaux vont à l'enfant $3$ : $|A_1 sect A_2|=1$. Les cadeaux sont forcément donnés à quelqu'un : $|A_1 sect A_2 sect A_3|=0$.]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 3), w: "a)", tete: [Les trois enfants jouent le même rôle : les trois ensembles ont $32$ éléments chacun, et les trois intersections de deux ensembles en ont $1$ chacune. Le nombre de distributions où un enfant au moins ne reçoit rien est :])[$ |A_1 union A_2 union A_3|=3 times 32-3 times 1+0=93 $
  
  Les autres distributions conviennent : $243-93=150$. *Il y a *$150$* distributions où chaque enfant reçoit au moins un cadeau.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 4), w: "a)", tete: [Il y a $4^6=4 thin 096$ distributions en tout. Si $k$ enfants choisis ne reçoivent rien, chaque cadeau va à l'un des $4 - k$ autres : il y a $(4-k)^6$ distributions. On peut choisir ces $k$ enfants de $binom(4, k)$ façons, c'est-à-dire $4$, $6$, $4$ et $1$ façons pour $k$ égal à $1$, $2$, $3$ et $4$. Le nombre de distributions où un enfant au moins ne reçoit rien est :])[#align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [], [], [$4 times 3^6-6 times 2^6+4 times 1^6-0$], [],
    [], [$=$], [$2 thin 916-384+4$], [],
    [], [$=$], [$2 thin 536$], []
  )]
  
  Comme $4 thin 096-2 thin 536=1 thin 560$, *il y a *$1 thin 560$* distributions où chaque enfant reçoit au moins un cadeau*.]]
  #ubu-item-bloc(numbering("1)", 4), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)")[L'univers est l'ensemble des $10$-uplets d'entiers de $1$ à $6$. Il contient $6^(10)=60 thin 466 thin 176$* issues*, équiprobables, car le dé est équilibré et les lancers sont indépendants.]
  #ubu-item(numbering("a)", 2), w: "a)")[À chaque lancer, il reste $6 - k$ faces possibles. *Il y a *$(6-k)^(10)$* issues* qui ne contiennent aucune des $k$ faces choisies.]
  #ubu-item(numbering("a)", 3), w: "a)")[Pour chaque face $j$, on note $B_j$ l'ensemble des issues où la face $j$ n'apparaît pas. On cherche le nombre d'issues qui ne sont dans aucun des ensembles $B_1$, …, $B_6$.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Il y a $binom(6, k)$ façons de choisir $k$ faces, donc $binom(6, k)$ intersections de $k$ ensembles, qui ont chacune $(6-k)^(10)$ éléments. Les coefficients sont $6$, $15$, $20$, $15$, $6$ et $1$. D'après la formule du crible, le nombre d'éléments de la réunion est :
  ]
  
  #align(center)[#grid(
    columns: (auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, left + horizon),
    [$$], [$6 times 5^(10)-15 times 4^(10)+20 times 3^(10)$],
    [$$], [$-15 times 2^(10)+6 times 1^(10)-0$]
  )]
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  On retranche ce nombre à $6^(10)$ :
  ]
  
  #align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [], [], [$6^(10)-6 times 5^(10)+15 times 4^(10)$], [],
    [], [], [$-20 times 3^(10)+15 times 2^(10)-6$], [],
    [], [$=$], [$16 thin 435 thin 440$], []
  )]
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Les issues sont équiprobables. La probabilité cherchée est donc :
  ]
  
  $ frac(16 thin 435 thin 440, 60 thin 466 thin 176) approx 0","272 $
  
  *En dix lancers, on a environ *$27$* % de chances seulement de voir les six faces.*]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item-bloc(numbering("1)", 5), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", tete: [Comme à la question 4), avec $m$ lancers, le terme de rang $k$ est $binom(6, k)(6-k)^m$. Le terme de rang $0$ est $6^m$, le nombre total d'issues.])[#ubu-code(```
  from math import comb
  
  def proba(m):
      total = 0
      for k in range(0, 7):
          signe = (-1) ** k
          nombre = comb(6, k) * (6 - k) ** m
          total = total + signe * nombre
      return total / 6 ** m
  
  m = 6
  while proba(m) <= 0.5:
      m = m + 1
  print(m, proba(m))
  ```)]
  #ubu-item(numbering("a)", 2), w: "a)")[Le programme affiche $13$ et une probabilité d'environ $0","514$. Pour $12$ lancers, la probabilité n'est que d'environ $0","438$. *Il faut *$13$* lancers pour avoir plus d'une chance sur deux de voir les six faces.*]]
]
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
#[
// <polices-du-corrige>
#set text(font: "Shantell Sans", weight: "light")
#show math.equation: set text(font: "Chiphre Math")
// </polices-du-corrige>
#block(width: 100%, fill: rgb("#f0f0f0"), inset: 10pt, radius: 4pt, above: 0.5em)[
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
  #context block(width: 100%, sticky: ubu-colle())[
  On compte tout, puis on corrige les répétitions, puis on corrige la correction, et ainsi de suite. Il s'agit de prouver que ces corrections tombent juste, puis de s'en servir.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)", tete: [*La formule.* On applique la formule pour deux ensembles à $A union B$ et $C$ :])[#align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$|A union B union C|$], [$=$], [$|A union B|+|C|$], [],
    [], [], [$-|(A union B) sect C|$], []
  )]
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  L'ensemble $(A union B) sect C$ est la réunion de $A sect C$ et de $B sect C$, dont l'intersection est $A sect B sect C$. Donc :
  ]
  
  #align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$|(A union B) sect C|$], [$=$], [$|A sect C|+|B sect C|$], [],
    [], [], [$-|A sect B sect C|$], []
  )]
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  On remplace, avec $|A union B|=|A|+|B|-|A sect B|$ :
  ]
  
  #align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$|A union B union C|$], [$=$], [$|A|+|B|+|C|$], [],
    [], [], [$-|A sect B|-|A sect C|-|B sect C|$], [],
    [], [], [$+|A sect B sect C|$], []
  )]
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  *Les entiers de *$1$* à *$1 thin 000$*.* On note $A$, $B$ et $C$ les ensembles des multiples de $2$, de $3$ et de $5$. Le nombre de multiples de $2$ est la partie entière de $display(frac(1 thin 000, 2))$, et de même pour les autres. On obtient $500$, $333$ et $200$ éléments, puis $166$ multiples de $6$, $100$ multiples de $10$, $66$ multiples de $15$ et $33$ multiples de $30$.
  ]
  
  #align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$|A union B union C|$], [$=$], [$500+333+200$], [],
    [], [], [$-166-100-66+33$], [],
    [], [$=$], [$734$], []
  )]
  
  Or $1 thin 000-734=266$. $266$* entiers ne sont multiples d'aucun des trois nombres.*]
  #ubu-item(numbering("1)", 2), w: "1)")[*Autant de parties paires que de parties impaires.* Enlever ou ajouter $s$ change le nombre d'éléments de $1$ : une partie de cardinal pair est associée à une partie de cardinal impair, et inversement. Si l'on recommence, on revient à la partie de départ. Les parties de $S$ sont donc groupées par paires, formées chacune d'une partie de cardinal pair et d'une partie de cardinal impair. *Il y en a autant de chaque sorte.*
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Comme $S$ a $binom(r, k)$ parties à $k$ éléments :
  ]
  
  $ binom(r, 0)+binom(r, 2)+...=binom(r, 1)+binom(r, 3)+... $
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  *La formule du crible.* Soit $x$ un élément de la réunion, qui appartient à exactement $r$ ensembles, avec $r gt.eq.slant 1$. Il appartient à l'intersection de $k$ ensembles si, et seulement si, ces $k$ ensembles sont choisis parmi les $r$ qui le contiennent : cela fait $binom(r, k)$ intersections, et aucune si $k > r$. La formule ajoute ces nombres si $k$ est impair, les retranche si $k$ est pair. L'élément $x$ est donc compté au total :
  ]
  
  $ binom(r, 1)-binom(r, 2)+binom(r, 3)-...plus.minus binom(r, r) $
  
  D'après l'égalité précédente, où l'on fait passer à droite tous les termes de gauche sauf le premier, ce nombre est égal à $binom(r, 0)=1$. *Chaque élément de la réunion est compté exactement une fois*, et un élément qui n'est dans aucun ensemble n'est jamais compté. Le total est donc le nombre d'éléments de la réunion.]
  #ubu-item(numbering("1)", 3), w: "1)")[*Cinq cadeaux, trois enfants.* Une distribution est un $5$-uplet : pour chaque cadeau, on choisit l'enfant qui le reçoit. Il y en a $3^5=243$ en tout. On note $A_i$ l'ensemble des distributions où l'enfant $i$ ne reçoit rien.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Si un enfant donné ne reçoit rien, chaque cadeau va à l'un des deux autres : $2^5=32$ distributions. Si deux enfants donnés ne reçoivent rien, tout va au troisième : $1$ distribution. Les trois enfants ne peuvent pas tous ne rien recevoir. Donc :
  ]
  
  $ |A_1 union A_2 union A_3|=3 times 32-3 times 1+0=93 $
  
  Comme $243-93=150$, *il y a *$150$* distributions qui conviennent*.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  *Six cadeaux, quatre enfants.* Il y a $4^6=4 thin 096$ distributions en tout. On choisit $k$ enfants qui ne reçoivent rien de $binom(4, k)$ façons, et il y a alors $(4-k)^6$ distributions. Le nombre de distributions où un enfant au moins ne reçoit rien est :
  ]
  
  #align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [], [], [$4 times 3^6-6 times 2^6+4 times 1^6-0$], [],
    [], [$=$], [$2 thin 916-384+4$], [],
    [], [$=$], [$2 thin 536$], []
  )]
  
  Comme $4 thin 096-2 thin 536=1 thin 560$, *il y a *$1 thin 560$* distributions qui conviennent*.]
  #ubu-item(numbering("1)", 4), w: "1)")[*Dix lancers.* L'univers est l'ensemble des $10$-uplets d'entiers de $1$ à $6$ : il a $6^(10)=60 thin 466 thin 176$ issues, équiprobables, car le dé est équilibré et les lancers sont indépendants. Pour chaque face $j$, on note $B_j$ l'ensemble des issues où la face $j$ n'apparaît pas.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  On choisit $k$ faces de $binom(6, k)$ façons, et $(6-k)^(10)$ issues ne contiennent aucune de ces faces. D'après la formule du crible, le nombre d'éléments de la réunion des ensembles $B_j$ est :
  ]
  
  #align(center)[#grid(
    columns: (auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, left + horizon),
    [$$], [$6 times 5^(10)-15 times 4^(10)+20 times 3^(10)$],
    [$$], [$-15 times 2^(10)+6 times 1^(10)-0$]
  )]
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  On retranche ce nombre à $6^(10)$ pour obtenir les issues où les six faces apparaissent :
  ]
  
  #align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [], [], [$6^(10)-6 times 5^(10)+15 times 4^(10)$], [],
    [], [], [$-20 times 3^(10)+15 times 2^(10)-6$], [],
    [], [$=$], [$16 thin 435 thin 440$], []
  )]
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  La probabilité cherchée est donc :
  ]
  
  $ frac(16 thin 435 thin 440, 60 thin 466 thin 176) approx 0","272 $
  
  *On a environ *$27$* % de chances de voir les six faces en dix lancers.*
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  *Le nombre de lancers.* Pour $m$ lancers, on remplace l'exposant $10$ par $m$. Le programme suivant cherche le premier $m$ qui convient ; `comb(6, k)` renvoie $binom(6, k)$.
  ]
  
  #ubu-code(```
  from math import comb
  
  def proba(m):
      total = 0
      for k in range(0, 7):
          signe = (-1) ** k
          nombre = comb(6, k) * (6 - k) ** m
          total = total + signe * nombre
      return total / 6 ** m
  
  m = 6
  while proba(m) <= 0.5:
      m = m + 1
  print(m, proba(m))
  ```)
  
  La probabilité est d'environ $0","438$ pour $12$ lancers et $0","514$ pour $13$ lancers. *Il faut *$13$* lancers.*]
]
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
#[
// <polices-du-corrige>
#set text(font: "Shantell Sans", weight: "light")
#show math.equation: set text(font: "Chiphre Math")
// </polices-du-corrige>
#block(width: 100%, fill: rgb("#f0f0f0"), inset: 10pt, radius: 4pt, above: 0.5em)[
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
  #context block(width: 100%, sticky: ubu-colle())[
  Compter directement les files qui passent est difficile. L'idée est de compter les files bloquées, en les transformant par une symétrie en chemins faciles à compter.
  ]
  
  #ubu-item-bloc(numbering("1)", 1), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)")[Pour MMDD, les hauteurs sont $1$, $2$, $1$, $0$ : elles ne sont jamais négatives. Pour MDDM, les hauteurs sont $1$, $0$, $-1$, $0$ : le troisième client paie avec $10$ € alors que la caisse n'a plus de billet de $5$ €. *La file MMDD passe, la file MDDM est bloquée.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [Une file qui passe commence par M et finit par D.])[#ubu-item([•], w: "•")[Pour $n = 1$ : MD, donc $c(1)=1$.]
  #ubu-item([•], w: "•")[Pour $n = 2$ : MMDD et MDMD, donc $c(2)=2$.]
  #ubu-item([•], w: "•")[Pour $n = 3$ : MMMDDD, MMDMDD, MMDDMD, MDMMDD et MDMDMD, donc $c(3)=5$.]]
  #ubu-item(numbering("a)", 3), w: "a)")[Une file est un mot de $2 n$ lettres, déterminé par les places de ses $n$ lettres M. Choisir ces places, c'est choisir une combinaison de $n$ places parmi $2 n$. *Il y a donc *$binom(2n, n)$* files.*]]
  #ubu-item-bloc(numbering("1)", 2), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)")[Les hauteurs du chemin bleu sont $1$, $0$, $-1$, … : il atteint $-1$ *après *$3$* clients*. On garde MDD et on échange les lettres de la suite MMMDD, qui devient DDDMM. *Le chemin réfléchi est MDDDDDMM, et il finit à la hauteur *$-2$*.*]
  #ubu-item(numbering("a)", 2), w: "a)")[Une file bloquée contient autant de M que de D, donc son chemin finit à la hauteur $0$. Après le premier passage à $-1$, il monte au total de $1$, pour aller de $-1$ à $0$. Une fois les lettres échangées, la suite descend au total de $1$ : elle va de $-1$ à $-2$. *Le chemin réfléchi finit à la hauteur *$-2$*.*
  
  Il a $2 n$ pas. Pour finir à $-2$, il doit contenir deux D de plus que de M. Il contient donc $n - 1$* lettres M et *$n + 1$* lettres D*, car la somme de ces deux nombres est $2 n$ et leur différence est $2$.]
  #ubu-item(numbering("a)", 3), w: "a)")[Ce chemin part de la hauteur $0$ et finit à la hauteur $n - 1 - ( n + 1 ) = -2$. Il varie de $1$ à chaque pas : pour aller de $0$ à $-2$, *il passe forcément par *$-1$.
  
  On garde le début jusqu'au premier passage à $-1$ et on échange M et D dans la suite. La suite allait de $-1$ à $-2$ ; elle va maintenant de $-1$ à $0$. On obtient un chemin qui finit à $0$, donc une file avec autant de M que de D. Elle est bloquée, puisqu'elle passe par $-1$.
  
  Le début n'a pas changé, donc le premier passage à $-1$ est au même endroit. Échanger deux fois les lettres redonne les lettres de départ : le chemin réfléchi de cette file est bien le chemin choisi. C'est la seule file possible, car le même échange permet de la retrouver à partir de son chemin réfléchi. *Chaque chemin de ce type provient donc d'une file bloquée et d'une seule.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 4), w: "a)", tete: [Il y a autant de files bloquées que de mots formés de $n - 1$ lettres M et de $n + 1$ lettres D. Un tel mot est déterminé par les places de ses $n + 1$ lettres D parmi $2 n$. *Il y a donc *$binom(2n, n+1)$* files bloquées.* Les files qui passent sont toutes les autres :])[$ c(n)=binom(2n, n)-binom(2n, n+1) $]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item-bloc(numbering("1)", 3), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", tete: [On utilise $(n+1)! =(n+1) times n!$ et $(n-1)! =display(frac(n!, n))$ :])[#align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$binom(2n, n+1)$], [$=$], [$display(frac((2n)!, (n+1)! thin (n-1)!))$], [],
    [], [$=$], [$display(frac(n, n+1)) times display(frac((2n)!, n! thin n!))$], [],
    [], [$=$], [$display(frac(n, n+1))binom(2n, n)$], []
  )]
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  On reporte ce résultat et on met $binom(2n, n)$ en facteur :
  ]
  
  #align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$c(n)$], [$=$], [$(1-display(frac(n, n+1)))binom(2n, n)$], [],
    [], [$=$], [$display(frac(1, n+1))binom(2n, n)$], []
  )]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [Pour $n = 3$, $display(frac(1, 4))binom(6, 3)=display(frac(20, 4))=5$ : c'est bien le nombre de files de la liste. Ensuite :])[#align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$c(4)$], [$=$], [$display(frac(1, 5))binom(8, 4)=display(frac(70, 5))=14$], [],
    [$c(5)$], [$=$], [$display(frac(1, 6))binom(10, 5)=display(frac(252, 6))=42$], [],
    [$c(6)$], [$=$], [$display(frac(1, 7))binom(12, 6)=display(frac(924, 7))=132$], []
  )]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 3), w: "a)", tete: [L'univers est l'ensemble des $binom(2n, n)$ files, équiprobables ; $c(n)$ d'entre elles passent. La probabilité est donc :])[$ frac(c(n), binom(2n, n))=frac(1, n+1) $
  
  Pour $20$ clients, $n = 10$ : $16 thin 796$ files passent sur $184 thin 756$, et *la probabilité est *$display(frac(1, 11)) approx 0","091$.
  
  Quand $n$ tend vers $+infinity$, $display(frac(1, n+1))$ tend vers $0$. *Plus la file est longue, plus il est probable que le caissier soit bloqué.*]]
  #ubu-item-bloc(numbering("1)", 4), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)")[La file passe, donc elle commence par M : le chemin est à la hauteur $1$. Il finit à la hauteur $0$, donc il y revient au moins une fois ; la lettre qui le ramène à $0$ pour la première fois est un D. On appelle X le morceau situé entre ce premier M et ce D, et Y le morceau situé après ce D.
  
  Le morceau X part de la hauteur $1$, finit à la hauteur $1$ et ne descend jamais sous $1$, car il n'y a pas de retour à $0$ plus tôt. Vu depuis la hauteur $1$, c'est le chemin d'une file qui passe. Le morceau Y part de $0$, finit à $0$ et n'est jamais négatif : c'est aussi une file qui passe. *La file s'écrit bien M, X, D, Y.*]
  #ubu-item(numbering("a)", 2), w: "a)")[Il y a $2 n + 2$ clients en tout, dont le premier M et le D du premier retour. Il reste donc $2 n + 2 - 2 - 2 k = 2 ( n - k )$ clients : *Y compte *$2 ( n - k )$* clients*, et $k$ peut prendre toutes les valeurs entières de $0$ à $n$.
  
  Réciproquement, si X et Y sont deux files qui passent, la file M, X, D, Y passe, et son premier retour à $0$ est ce D. Pour $k$ fixé, on choisit X de $c(k)$ façons, puis Y de $c(n-k)$ façons : d'après le principe multiplicatif, il y a $c(k) times c(n-k)$ files.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Les cas $k = 0$, $k = 1$, …, $k = n$ sont disjoints. D'après le principe additif, on ajoute ces nombres :
  ]
  
  #align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$c(n+1)$], [$=$], [$c(0) times c(n)$], [],
    [], [], [$+c(1) times c(n-1)$], [],
    [], [], [$+...+c(n) times c(0)$], []
  )]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 3), w: "a)", tete: [Avec $n = 3$ :])[#align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$c(4)$], [$=$], [$1 times 5+1 times 2+2 times 1+5 times 1$], [],
    [], [$=$], [$5+2+2+5$], [],
    [], [$=$], [$14$], []
  )]]]
  #ubu-item-bloc(numbering("1)", 5), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)")[On remplace chaque parenthèse ouvrante par M et chaque parenthèse fermante par D. La hauteur est alors le nombre de parenthèses ouvertes qui ne sont pas encore refermées. L'écriture est correcte quand ce nombre n'est jamais négatif et finit à $0$ : c'est exactement la condition d'une file qui passe. *Il y a donc *$c(n)$* écritures correctes.*
  
  Pour $n = 3$, on traduit les cinq files : `((()))`, `(()())`, `(())()`, `()(())` et `()()()`.]
  #ubu-item(numbering("a)", 2), w: "a)")[Un quadrilatère se découpe en traçant l'une de ses deux diagonales : $t(4)=2$. Un pentagone se découpe en $3$ triangles, avec $2$ diagonales qui ne se coupent pas à l'intérieur. Deux telles diagonales partent forcément d'un même sommet, et il y a $5$ sommets : $t(5)=5$.]
  #ubu-item(numbering("a)", 3), w: "a)")[Le côté fixé a deux extrémités. Il reste $n + 1$ sommets, parmi lesquels se trouve le troisième sommet du triangle. Les $n$ autres sont répartis de part et d'autre du triangle : $k$ d'un côté, $n - k$ de l'autre, avec $k$ de $0$ à $n$.
  
  Du premier côté, il reste à découper le polygone formé par ces $k$ sommets et par $2$ sommets du triangle : il a $k + 2$ côtés, donc $t(k+2)$ découpages. (Pour $k = 0$, c'est un segment, un côté du polygone : la convention $t(2)=1$ convient.) De l'autre côté, il y a de même $t(n-k+2)$ découpages. D'après le principe multiplicatif, il y a $t(k+2) times t(n-k+2)$ découpages pour $k$ fixé.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Chaque valeur de $k$ correspond à un troisième sommet différent, donc ces cas sont disjoints. On les ajoute, pour $k$ de $0$ à $n$ :
  ]
  
  #align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$t(n+3)$], [$=$], [$t(2) times t(n+2)$], [],
    [], [], [$+t(3) times t(n+1)$], [],
    [], [], [$+...+t(n+2) times t(2)$], []
  )]
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  On pose $s(n)=t(n+2)$. Alors $s(0)=1=c(0)$, et la relation s'écrit :
  ]
  
  #align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$s(n+1)$], [$=$], [$s(0) times s(n)$], [],
    [], [], [$+s(1) times s(n-1)$], [],
    [], [], [$+...+s(n) times s(0)$], []
  )]
  
  C'est la relation de la question 4). Elle calcule chaque terme à partir de tous les précédents : les deux suites ont le même premier terme, donc le même deuxième, puis le même troisième, et ainsi de suite. *Pour tout entier naturel *$n$*, *$t(n+2)=c(n)$*.*
  
  Pour un hexagone, $t(6)=c(4)=14$ : *il y a *$14$* découpages*.]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 6), w: "1)", tete: [À chaque tour, on ajoute le produit $c(k) times c(n-k)$.])[#ubu-code(```
  def catalan(m):
      c = [1]
      for n in range(m):
          somme = 0
          for k in range(n + 1):
              somme = somme + c[k] * c[n - k]
          c.append(somme)
      return c
  
  print(catalan(10))
  ```)
  
  Le programme affiche les nombres $1$, $1$, $2$, $5$, $14$, $42$, $132$, $429$, $1 thin 430$, $4 thin 862$ et $16 thin 796$. *On retrouve les valeurs de la question 3)*, dont $c(10)=16 thin 796$.]
]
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
#[
// <polices-du-corrige>
#set text(font: "Shantell Sans", weight: "light")
#show math.equation: set text(font: "Chiphre Math")
// </polices-du-corrige>
#block(width: 100%, fill: rgb("#f0f0f0"), inset: 10pt, radius: 4pt, above: 0.5em)[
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
  #context block(width: 100%, sticky: ubu-colle())[
  On compte les files bloquées plutôt que celles qui passent : la réflexion les transforme en chemins faciles à compter.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)")[*La liste.* Pour $n = 3$, les files qui passent sont MMMDDD, MMDMDD, MMDDMD, MDMMDD et MDMDMD : *il y en a *$5$.
  
  *D'une file bloquée à un chemin qui finit à *$-2$*.* Une file bloquée contient autant de M que de D : son chemin finit à la hauteur $0$. Après le premier passage à $-1$, il monte au total de $1$. Une fois les lettres échangées, cette partie descend au total de $1$ : *le nouveau chemin finit à *$-2$.
  
  *Le retour.* On prend un chemin de $2 n$ pas qui finit à $-2$. Il part de $0$ et varie de $1$ à chaque pas, donc il passe par $-1$. On garde le début jusqu'au premier passage à $-1$ et on échange les lettres de la suite, qui va maintenant de $-1$ à $0$. On obtient une file avec autant de M que de D, bloquée car elle passe par $-1$. Le premier passage à $-1$ n'a pas bougé, et échanger deux fois les lettres redonne les lettres de départ. La réflexion de cette file est donc bien le chemin choisi, et c'est la seule file possible. *Les files bloquées correspondent exactement aux chemins qui finissent à *$-2$*.*
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  *Les nombres.* Un chemin de $2 n$ pas qui finit à $-2$ contient deux D de plus que de M : $n + 1$ lettres D et $n - 1$ lettres M. Il est déterminé par les places de ses D, donc il y a $binom(2n, n+1)$ files bloquées. En tout, une file est déterminée par les places de ses $n$ lettres M : il y en a $binom(2n, n)$. Donc :
  ]
  
  $ c(n)=binom(2n, n)-binom(2n, n+1) $
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Avec $(n+1)! =(n+1) times n!$ et $(n-1)! =display(frac(n!, n))$ :
  ]
  
  #align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$binom(2n, n+1)$], [$=$], [$display(frac((2n)!, (n+1)! thin (n-1)!))$], [],
    [], [$=$], [$display(frac(n, n+1))binom(2n, n)$], []
  )]
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  On met $binom(2n, n)$ en facteur :
  ]
  
  #align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$c(n)$], [$=$], [$(1-display(frac(n, n+1)))binom(2n, n)$], [],
    [], [$=$], [$display(frac(1, n+1))binom(2n, n)$], []
  )]
  
  Pour $n = 3$, on retrouve $display(frac(20, 4))=5$.]
  #ubu-item(numbering("1)", 2), w: "1)")[L'univers est l'ensemble des $binom(2n, n)$ files, équiprobables, et $c(n)$ d'entre elles passent. *La probabilité que la file passe est donc *$display(frac(1, n+1))$*.*
  
  Pour $20$ clients, $n = 10$ : *la probabilité est *$display(frac(1, 11)) approx 0","091$ ($16 thin 796$ files sur $184 thin 756$). Quand $n$ tend vers $+infinity$, elle *tend vers *$0$ : une longue file est presque toujours bloquée.]
  #ubu-item(numbering("1)", 3), w: "1)")[Une file de $2 n + 2$ clients qui passe commence par M et revient à la hauteur $0$ au moins une fois, à la fin. La lettre du premier retour est un D. On note X la partie située entre ce premier M et ce D, et Y la partie située après ce D.
  
  La partie X va de la hauteur $1$ à la hauteur $1$ sans descendre sous $1$, sinon il y aurait un retour plus tôt : vue depuis la hauteur $1$, c'est une file qui passe. La partie Y va de $0$ à $0$ sans être négative : c'est aussi une file qui passe. Réciproquement, si X et Y sont deux files qui passent, la file M, X, D, Y passe, et son premier retour à $0$ est ce D.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Si X compte $2 k$ clients, Y en compte $2 n + 2 - 2 - 2 k = 2 ( n - k )$, avec $k$ de $0$ à $n$. D'après le principe multiplicatif, il y a $c(k) times c(n-k)$ files pour $k$ fixé. Ces cas sont disjoints. D'après le principe additif :
  ]
  
  #align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$c(n+1)$], [$=$], [$c(0) times c(n)$], [],
    [], [], [$+c(1) times c(n-1)$], [],
    [], [], [$+...+c(n) times c(0)$], []
  )]]
  #ubu-item(numbering("1)", 4), w: "1)")[On prend un polygone à $n + 3$ côtés et on fixe un côté. Dans un découpage, ce côté appartient à un seul triangle, dont le troisième sommet est l'un des $n + 1$ autres sommets. Il reste $n$ sommets, répartis de part et d'autre du triangle : $k$ d'un côté, $n - k$ de l'autre, avec $k$ de $0$ à $n$.
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Du premier côté, il reste à découper un polygone formé par ces $k$ sommets et $2$ sommets du triangle : il a $k + 2$ côtés. (Pour $k = 0$, c'est un segment, et $t(2)=1$ convient.) De l'autre côté, il reste un polygone à $n - k + 2$ côtés. Il y a donc $t(k+2) times t(n-k+2)$ découpages pour $k$ fixé. Chaque valeur de $k$ correspond à un troisième sommet différent : les cas sont disjoints, on les ajoute.
  ]
  
  #align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$t(n+3)$], [$=$], [$t(2) times t(n+2)$], [],
    [], [], [$+t(3) times t(n+1)$], [],
    [], [], [$+...+t(n+2) times t(2)$], []
  )]
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  On pose $s(n)=t(n+2)$. Alors $s(0)=1=c(0)$, et la relation s'écrit :
  ]
  
  #align(center)[#grid(
    columns: (auto, auto, auto, auto),
    column-gutter: 0.5em,
    row-gutter: 1em,
    align: (right + horizon, center + horizon, left + horizon, left + horizon),
    [$s(n+1)$], [$=$], [$s(0) times s(n)$], [],
    [], [], [$+s(1) times s(n-1)$], [],
    [], [], [$+...+s(n) times s(0)$], []
  )]
  
  C'est la relation de la question 3). Elle calcule chaque terme à partir de tous les précédents, et les deux suites ont le même premier terme : elles sont donc égales. *Pour tout entier naturel *$n$*, *$t(n+2)=c(n)$*.*
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Pour un hexagone :
  ]
  
  $ t(6)=c(4)=frac(1, 5)binom(8, 4)=frac(70, 5)=14 $
  
  *Il y a *$14$* découpages d'un hexagone.*]
]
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
#[
// <polices-du-corrige>
#set text(font: "Shantell Sans", weight: "light")
#show math.equation: set text(font: "Chiphre Math")
// </polices-du-corrige>
#block(width: 100%, fill: rgb("#f0f0f0"), inset: 10pt, radius: 4pt, above: 0.5em)[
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
  #context block(width: 100%, sticky: ubu-colle())[
  On range les rangées par familles. Si toutes les familles, sauf celles des rangées unicolores, ont exactement $p$ rangées, alors le nombre de rangées non unicolores est un multiple de $p$.
  ]
  
  #ubu-item-bloc(numbering("1)", 1), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)")[Les rangées unicolores BBB et OOO forment chacune une famille d'une seule rangée. Les six autres se regroupent en deux familles de trois rangées : BBO, BOB, OBB d'une part, et OOB, OBO, BOO d'autre part. *Il y a *$4$* familles, donc *$4$* colliers.*]
  #ubu-item(numbering("a)", 2), w: "a)")[La famille de BBOO est BBOO, BOOB, OOBB, OBBO : elle contient $4$ rangées. Décaler BOBO donne OBOB, puis de nouveau BOBO : sa famille ne contient que $2$ rangées.
  
  *Des familles de rangées non unicolores peuvent donc avoir des tailles différentes.* D'ailleurs, il y a $2^4-2=14$ rangées non unicolores de $4$ perles, et $14$ n'est pas un multiple de $4$. Remarquons que $4$ n'est pas premier.]]
  #ubu-item-bloc(numbering("1)", 2), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)")[Le décalage de $p$ redonne la rangée de départ. Il y a donc au moins un entier qui convient entre $1$ et $p$, et on prend le plus petit.]
  #ubu-item(numbering("a)", 2), w: "a)")[Le décalage de $s$ ne change pas la rangée. En le répétant $q$ fois, on ne la change toujours pas : le décalage de $s times q$ redonne la rangée de départ. Or décaler de $p$, c'est décaler de $s times q$, puis de $r$. Le décalage de $p$ redonne la rangée de départ, donc *le décalage de *$r$* aussi*.
  
  Si $r$ n'était pas nul, ce serait un entier convenable, compris entre $1$ et $s - 1$, donc plus petit que $s$. C'est impossible, car $s$ est le plus petit. *Donc *$r = 0$*.*
  
  Ainsi $p=s times q$ : $s$ est un diviseur de $p$. Comme $p$ est premier, $s = 1$* ou *$s = p$.]
  #ubu-item(numbering("a)", 3), w: "a)")[Si $s = 1$, décaler de $1$ ne change pas la rangée. La première perle a donc la même couleur que la deuxième, la deuxième la même que la troisième, et ainsi de suite : toutes les perles ont la même couleur. Réciproquement, décaler une rangée unicolore ne la change pas, donc $s = 1$.
  
  *La famille d'une rangée unicolore contient une seule rangée.*]
  #ubu-item(numbering("a)", 4), w: "a)")[Supposons que les décalages de $i$ et de $j$ donnent la même rangée, avec $0 lt.eq.slant i<j lt.eq.slant p-1$. On décale encore ces deux rangées égales de $p - i$. La première a été décalée de $p$ en tout : c'est la rangée de départ. La seconde a été décalée de $p + ( j - i )$ en tout, c'est-à-dire de $j - i$, puisqu'un décalage de $p$ ne change rien.
  
  Le décalage de $j - i$ redonne donc la rangée de départ, avec $1 lt.eq.slant j-i<p$. C'est impossible, car $p$ est le plus petit entier qui convient. Les $p$ rangées sont donc toutes différentes.
  
  Décaler de $p$ ou plus n'apporte aucune rangée nouvelle. *La famille contient exactement *$p$* rangées.*]]
  #ubu-item-bloc(numbering("1)", 3), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)")[Une rangée est un $p$-uplet d'éléments d'un ensemble à $a$ éléments : *il y a *$a^p$* rangées*. Parmi elles, $a$ sont unicolores, une par couleur : *il y en a donc *$a^p-a$* qui ne sont pas unicolores*.
  
  Ces $a^p-a$ rangées sont réparties en familles sans élément commun, car chaque rangée appartient à une seule famille. D'après la question 2), chacune de ces familles contient exactement $p$ rangées. Le nombre $a^p-a$ est donc $p$ fois le nombre de ces familles : $p$* divise *$a^p-a$. C'est le petit théorème de Fermat.]
  #ubu-item(numbering("a)", 2), w: "a)")[Un collier correspond à une famille. Il y a $a$ familles de rangées unicolores, et $display(frac(a^p-a, p))$ familles de $p$ rangées. *Le nombre de colliers est donc *$display(frac(a^p-a, p))+a$*.*
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  Pour $p = 5$ et $a = 3$ :
  ]
  
  $ frac(3^5-3, 5)+3=frac(240, 5)+3=48+3=51 $
  
  *Il y a *$51$* colliers de *$5$* perles avec *$3$* couleurs.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 3), w: "a)", tete: [On met $a$ en facteur :])[$ a^p-a=a times (a^(p-1)-1) $
  
  Le nombre premier $p$ divise ce produit. Il divise donc $a$ ou $a^(p-1)-1$. Comme il ne divise pas $a$, *il divise *$a^(p-1)-1$.]]
  #ubu-item-bloc(numbering("1)", 4), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)")[Si $n$ était premier, il diviserait $2^n-2$, d'après la question 3) a) avec $a = 2$. Donc, *si *$n$* ne divise pas *$2^n-2$*, alors *$n$* n'est pas premier*.
  
  Pour $n = 9$, $2^9-2=510$ et $510=9 times 56+6$. Le reste n'est pas nul, donc $9$ ne divise pas $510$ : $9$* n'est pas premier*. On l'a montré sans chercher de diviseur.]
  #ubu-item(numbering("a)", 2), w: "a)")[Le reste de $2^(341)$ dans la division par $341$ est $2$. Il existe donc un entier $q$ tel que $2^(341)=341 times q+2$, et $2^(341)-2=341 times q$. *Le nombre *$341$* divise *$2^(341)-2$* : il réussit le test.*]
  #ubu-item(numbering("a)", 3), w: "a)")[On calcule $11 times 31=341$ : le nombre $341$ n'est pas premier, et pourtant il réussit le test. *Un nombre qui réussit le test n'est pas forcément premier* : la réciproque du théorème est fausse.
  
  Le test ne se trompe jamais quand il répond « non premier », mais il ne permet pas de répondre « premier ».]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item-bloc(numbering("1)", 5), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", tete: [Chaque fois que l'on rencontre une rangée qui n'est dans aucune famille déjà vue, on compte un collier de plus, puis on note toutes les rangées de sa famille.])[#ubu-code(```
  from itertools import product
  
  def colliers(p, a):
      vues = set()
      total = 0
      for x in product(range(a), repeat=p):
          if x not in vues:
              total = total + 1
              for k in range(p):
                  vues.add(x[k:] + x[:k])
      return total
  
  print(colliers(5, 3))
  ```)
  
  Le programme affiche $51$, comme à la question 3) b).]
  #ubu-item(numbering("a)", 2), w: "a)")[L'instruction `colliers(4, 2)` renvoie $6$. La formule donnerait $display(frac(14, 4))+2=5","5$, qui n'est même pas un entier. Elle ne s'applique pas, car $4$* n'est pas premier* : la famille de BOBO n'a que $2$ rangées, et non $4$.]]
]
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
#[
// <polices-du-corrige>
#set text(font: "Shantell Sans", weight: "light")
#show math.equation: set text(font: "Chiphre Math")
// </polices-du-corrige>
#block(width: 100%, fill: rgb("#f0f0f0"), inset: 10pt, radius: 4pt, above: 0.5em)[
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
  #context block(width: 100%, sticky: ubu-colle())[
  On range les rangées par familles. Quand $p$ est premier, toutes les familles ont $p$ rangées, sauf celles des rangées d'une seule couleur : c'est ce qui donne la divisibilité.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)")[*Avec *$4$* perles.* La famille de BBOO est BBOO, BOOB, OOBB, OBBO : elle a $4$ rangées. Celle de BOBO est BOBO, OBOB : *elle n'en a que *$2$. Le nombre $4$ n'est pas premier.
  
  *Avec *$p$* premier.* L'entier $s$ existe, car le décalage de $p$ redonne la rangée. On écrit $p=s times q+r$, avec $0 lt.eq.slant r<s$. Décaler de $s$ ne change pas la rangée, donc décaler de $s times q$ non plus. Décaler de $p$, c'est décaler de $s times q$, puis de $r$ : comme le décalage de $p$ redonne la rangée, celui de $r$ aussi. Si $r$ n'était pas nul, il serait plus petit que $s$ et conviendrait, ce qui est impossible. Donc $r = 0$, et $s$ divise $p$. Comme $p$ est premier, $s = 1$ ou $s = p$.
  
  Si $s = 1$, chaque perle a la même couleur que la suivante : toutes les perles ont la même couleur. Pour une rangée qui a au moins deux couleurs, on a donc $s = p$.
  
  Montrons que les décalages de $0$, $1$, …, $p - 1$ donnent alors des rangées toutes différentes. Supposons que ceux de $i$ et de $j$ donnent la même rangée, avec $0 lt.eq.slant i<j lt.eq.slant p-1$. On décale encore ces deux rangées de $p - i$ : la première redevient la rangée de départ, et la seconde est la rangée de départ décalée de $p + ( j - i )$, donc de $j - i$. Le décalage de $j - i$ redonnerait ainsi la rangée, avec $1 lt.eq.slant j-i<p$ : c'est impossible, puisque $s = p$.
  
  Décaler de $p$ ou plus n'apporte rien de nouveau. *La famille contient exactement *$p$* rangées.*]
  #ubu-item(numbering("1)", 2), w: "1)")[*Le théorème.* Il y a $a^p$ rangées, dont $a$ d'une seule couleur. Il en reste $a^p-a$. On peut toujours revenir en arrière (décaler de $k$, puis de $p - k$, redonne la rangée), donc chaque rangée appartient à une seule famille. Les $a^p-a$ rangées sont ainsi réparties en familles de $p$ rangées, sans élément commun. *Donc *$p$* divise *$a^p-a$*.*
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  *Les colliers.* Un collier correspond à une famille. Il y a $a$ familles d'une rangée et $display(frac(a^p-a, p))$ familles de $p$ rangées. *Le nombre de colliers est *$display(frac(a^p-a, p))+a$*.* Pour $p = 5$ et $a = 3$ :
  ]
  
  $ frac(3^5-3, 5)+3=frac(240, 5)+3=48+3=51 $
  
  *On peut fabriquer *$51$* colliers.*]
  #ubu-item(numbering("1)", 3), w: "1)")[*Le nombre *$9$*.* Si $9$ était premier, il diviserait $2^9-2$, d'après la question 2) avec $a = 2$. Or $2^9-2=510=9 times 56+6$ : le reste est $6$, il n'est pas nul. *Donc *$9$* n'est pas premier.*
  
  *La proposition de l'élève.* C'est la réciproque du théorème. L'instruction `pow(2, 341, 341)` renvoie $2$ : il existe un entier $q$ tel que $2^(341)=341 times q+2$, donc $341$ divise $2^(341)-2$. Pourtant, $341=11 times 31$ n'est pas premier. *La proposition est fausse* : ce test permet de prouver qu'un nombre n'est pas premier, mais pas qu'il est premier.]
]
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
#[
// <polices-du-corrige>
#set text(font: "Shantell Sans", weight: "light")
#show math.equation: set text(font: "Chiphre Math")
// </polices-du-corrige>
#block(width: 100%, fill: rgb("#f0f0f0"), inset: 10pt, radius: 4pt, above: 0.5em)[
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
  #context block(width: 100%, sticky: ubu-colle())[
  On part d'une seule personne et on regarde tous les traits qui en partent : comme il n'y a que deux couleurs, l'une d'elles revient souvent. Cela suffit pour conclure.
  ]
  
  #ubu-item-bloc(numbering("1)", 1), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)")[$5$* traits* partent de A, un vers chacune des autres personnes. Ces $5$ traits sont rangés dans $2$ couleurs. D'après le principe des tiroirs, *au moins *$3$* traits sont de la même couleur*.]
  #ubu-item(numbering("a)", 2), w: "a)")[Si l'un des traits du triangle XYZ est bleu, par exemple celui qui relie X et Y, alors les trois traits entre A, X et Y sont bleus : *le triangle AXY est uni*, et ces trois personnes sont amies deux à deux.
  
  Si aucun de ces traits n'est bleu, ils sont tous les trois orange : *le triangle XYZ est uni*, et ces trois personnes sont inconnues deux à deux.]
  #ubu-item(numbering("a)", 3), w: "a)")[Si les trois traits de même couleur sont orange, le raisonnement est le même en échangeant les deux couleurs. Dans tous les cas, il y a un triangle uni. *Parmi six personnes, il y en a toujours trois amies deux à deux, ou trois inconnues deux à deux.*]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 2), w: "1)", tete: [Voici le coloriage demandé.])[#import "@preview/cetz:0.3.0"
  
  #align(center)[
  #cetz.canvas({
    import cetz.draw: *
    scale(x: 1.3542, y: 1.3542)
    rect((-2.4, -2.1), (2.4, 2.4), stroke: none)
    content((-2.4, 2.4), anchor: "north-west", box(width: 6.5cm, height: 6.094cm, clip: true, place(top + left, dx: -1cm, dy: -1cm, cetz.canvas({
      import cetz.draw: *
      scale(x: 1.3542, y: 1.3542)
      rect((-3.138, -2.838), (3.138, 3.138), stroke: none)
      // element seg_6
      line((0, 2), (1.902, 0.618), stroke: rgb("#2563eb") + 2pt)
      // element seg_7
      line((1.902, 0.618), (1.176, -1.618), stroke: rgb("#2563eb") + 2pt)
      // element seg_8
      line((1.176, -1.618), (-1.176, -1.618), stroke: rgb("#2563eb") + 2pt)
      // element seg_9
      line((-1.176, -1.618), (-1.902, 0.618), stroke: rgb("#2563eb") + 2pt)
      // element seg_10
      line((-1.902, 0.618), (0, 2), stroke: rgb("#2563eb") + 2pt)
      // element seg_11
      line((0, 2), (1.176, -1.618), stroke: (paint: rgb("#b65a00"), thickness: 2pt, dash: "dotted"))
      // element seg_12
      line((1.176, -1.618), (-1.902, 0.618), stroke: (paint: rgb("#b65a00"), thickness: 2pt, dash: "dotted"))
      // element seg_13
      line((-1.902, 0.618), (1.902, 0.618), stroke: (paint: rgb("#b65a00"), thickness: 2pt, dash: "dotted"))
      // element seg_14
      line((1.902, 0.618), (-1.176, -1.618), stroke: (paint: rgb("#b65a00"), thickness: 2pt, dash: "dotted"))
      // element seg_15
      line((-1.176, -1.618), (0, 2), stroke: (paint: rgb("#b65a00"), thickness: 2pt, dash: "dotted"))
      // element pt_1
      circle((0, 2), radius: 0.059, fill: rgb("#000000"), stroke: none)
      // element pt_2
      circle((1.902, 0.618), radius: 0.059, fill: rgb("#000000"), stroke: none)
      // element pt_3
      circle((1.176, -1.618), radius: 0.059, fill: rgb("#000000"), stroke: none)
      // element pt_4
      circle((-1.176, -1.618), radius: 0.059, fill: rgb("#000000"), stroke: none)
      // element pt_5
      circle((-1.902, 0.618), radius: 0.059, fill: rgb("#000000"), stroke: none)
    }))))
  })
  ]
  
  *Pas de triangle bleu.* Les deux voisins bleus d'un point sont les deux points placés juste avant et juste après lui sur le pentagone. Ces deux points ne sont pas voisins : ils sont reliés en orange. Deux traits bleus qui partent d'un même point ne se complètent donc jamais en un triangle bleu.
  
  *Pas de triangle orange.* Un point est relié en orange aux deux points du côté opposé. Ces deux points sont voisins : ils sont reliés en bleu. Deux traits orange qui partent d'un même point ne se complètent donc jamais en un triangle orange.
  
  *Aucun triangle n'est uni : le résultat n'est plus vrai avec cinq personnes.* Six est donc le plus petit nombre de personnes qui convient.]
  #ubu-item-bloc(numbering("1)", 3), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)")[Un triangle est une combinaison de $3$ points parmi $6$ : il y a $binom(6, 3)=20$* triangles*.
  
  Un triangle uni ne contient *aucun* angle bicolore. Dans un triangle qui n'est pas uni, deux côtés ont la même couleur et le troisième a l'autre couleur. L'angle formé par les deux côtés de même couleur n'est pas bicolore ; les deux autres le sont. Il contient donc *exactement *$2$ angles bicolores.]
  #ubu-item(numbering("a)", 2), w: "a)")[Pour former un angle bicolore en ce point, on choisit un trait bleu ($b$ choix), puis un trait orange ($5 - b$ choix). D'après le principe multiplicatif, il y en a $b ( 5 - b )$. On calcule ce nombre pour toutes les valeurs de $b$ : il vaut $0$ pour $b = 0$ et $b = 5$, $4$ pour $b = 1$ et $b = 4$, $6$ pour $b = 2$ et $b = 3$. *Il est donc toujours inférieur ou égal à *$6$*.*]
  #ubu-item(numbering("a)", 3), w: "a)")[Il y a $6$ points, donc *au plus *$6 times 6=36$* angles bicolores*. Chaque angle bicolore appartient à un seul triangle, formé par les extrémités de ses deux traits. Chaque triangle qui n'est pas uni en contient $2$. Le nombre de ces triangles est donc *au plus *$display(frac(36, 2))=18$.
  
  Or il y a $20$ triangles, et $20 - 18 = 2$. *Il y a toujours au moins deux triangles unis.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 4), w: "a)", tete: [Il y a $binom(6, 2)=15$ traits, et $2$ couleurs possibles pour chacun : $2^(15)=32 thin 768$* coloriages*.])[#ubu-code(```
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
          z = lien[j, k]
          if x == y and y == z:
              unis = unis + 1
      if unis < minimum:
          minimum = unis
  print(minimum)
  ```)
  
  Le programme affiche $2$. Il confirme la question 3) c), et il montre en plus que l'on ne peut pas faire mieux : certains coloriages ont exactement deux triangles unis.]]
  #ubu-item-bloc(numbering("1)", 4), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)")[A est reliée à $9$ personnes. Si A avait au plus $3$ amis et au plus $5$ inconnus, il n'y aurait que $8$ personnes au plus. C'est impossible : *A a au moins *$4$* amis ou au moins *$6$* inconnus*.]
  #ubu-item(numbering("a)", 2), w: "a)")[Si deux de ces quatre personnes sont amies, elles forment avec A *trois personnes amies deux à deux*. Sinon, ces quatre personnes sont toutes inconnues entre elles : ce sont *quatre personnes inconnues deux à deux*.]
  #ubu-item(numbering("a)", 3), w: "a)")[D'après la question 1), parmi ces six personnes, il y en a trois amies deux à deux ou trois inconnues deux à deux. Dans le premier cas, c'est terminé. Dans le second, on ajoute A, qui est inconnue de ces trois personnes : on obtient *quatre personnes inconnues deux à deux*.
  
  *Dans tous les cas, le résultat est démontré pour dix personnes.*]]
  #ubu-item-bloc(numbering("1)", 5), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)")[A est reliée à $16$ personnes. Si chacune des trois couleurs apparaissait au plus $5$ fois, il y aurait au plus $3 times 5=15$ traits. *Une couleur apparaît donc au moins *$6$* fois.*]
  #ubu-item(numbering("a)", 2), w: "a)")[On suppose que cette couleur est le bleu ; le raisonnement est le même pour les deux autres. On regarde les traits qui relient entre elles six personnes jointes à A en bleu.
  
  Si l'un de ces traits est bleu, il forme avec A un triangle bleu. Sinon, ces traits n'ont que deux couleurs, orange et gris. On a alors six points et deux couleurs : d'après la question 1), il y a un triangle uni.
  
  *Parmi dix-sept personnes et avec trois sortes de liens, il y a toujours un triangle uni.*]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item-bloc(numbering("1)", 6), w: "1)")[#ubu-item(numbering("a)", 1), w: "a)", tete: [Un trait correspond à une paire de personnes : il y en a $binom(10, 2)=45$. Les lancers sont indépendants, donc la probabilité que les $45$ traits soient tous bleus est $display(frac(1, 2^(45)))$. C'est la même pour l'orange. Ces deux évènements sont incompatibles, donc la probabilité que le groupe soit uni est :])[$ frac(1, 2^(45))+frac(1, 2^(45))=frac(2, 2^(45))=frac(1, 2^(44)) $]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("a)", 2), w: "a)", tete: [Il y a $binom(100, 10)$ groupes de $10$ personnes. La probabilité que l'un au moins soit uni est inférieure ou égale à la somme de leurs probabilités, qui sont toutes égales à $display(frac(1, 2^(44)))$ :])[$ frac(17 thin 310 thin 309 thin 456 thin 440, 2^(44)) approx 0","984 $
  
  *Cette probabilité est donc inférieure à *$0","99$*.*]
  #ubu-item(numbering("a)", 3), w: "a)")[L'évènement contraire, « aucun groupe de $10$ personnes n'est uni », a donc une probabilité supérieure à $0","01$. Cette probabilité n'est pas nulle : au moins un tirage réalise cet évènement. *Il existe donc une assemblée de *$100$* personnes sans *$10$* personnes amies deux à deux ni *$10$* personnes inconnues deux à deux.*
  
  *On n'a pourtant trouvé aucun exemple* : la preuve garantit qu'il en existe un, sans le montrer. C'est toute l'originalité de cette méthode, où le hasard sert à démontrer un résultat certain.]]
]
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
#[
// <polices-du-corrige>
#set text(font: "Shantell Sans", weight: "light")
#show math.equation: set text(font: "Chiphre Math")
// </polices-du-corrige>
#block(width: 100%, fill: rgb("#f0f0f0"), inset: 10pt, radius: 4pt, above: 0.5em)[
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
  #context block(width: 100%, sticky: ubu-colle())[
  On part d'une seule personne et on regarde tous les traits qui en partent. Comme il n'y a que deux couleurs, l'une d'elles revient souvent, et cela suffit pour conclure.
  ]
  
  #ubu-item(numbering("1)", 1), w: "1)", tete: [On choisit une personne A. $5$ traits partent de A, rangés dans $2$ couleurs : d'après le principe des tiroirs, au moins $3$ sont de la même couleur. On suppose qu'ils sont bleus et qu'ils relient A à X, Y et Z.])[#ubu-item([•], w: "•")[Si l'un des traits entre X, Y et Z est bleu, par exemple celui qui relie X et Y, alors A, X et Y forment un groupe uni : ces trois personnes sont amies deux à deux.]
  #ubu-item([•], w: "•")[Si aucun de ces traits n'est bleu, ils sont tous orange : X, Y et Z forment un groupe uni de trois personnes inconnues deux à deux.]
  #ubu-item([•], w: "•")[Si les trois traits qui partent de A sont orange, le raisonnement est le même en échangeant les deux couleurs. *Parmi six personnes, il y a donc toujours un groupe uni de trois personnes.*]]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 2), w: "1)", tete: [On place les points aux sommets d'un pentagone régulier. On colorie les $5$ côtés en bleu et les $5$ diagonales en orange.])[#import "@preview/cetz:0.3.0"
  
  #align(center)[
  #cetz.canvas({
    import cetz.draw: *
    scale(x: 1.3542, y: 1.3542)
    rect((-2.4, -2.1), (2.4, 2.4), stroke: none)
    content((-2.4, 2.4), anchor: "north-west", box(width: 6.5cm, height: 6.094cm, clip: true, place(top + left, dx: -1cm, dy: -1cm, cetz.canvas({
      import cetz.draw: *
      scale(x: 1.3542, y: 1.3542)
      rect((-3.138, -2.838), (3.138, 3.138), stroke: none)
      // element seg_6
      line((0, 2), (1.902, 0.618), stroke: rgb("#2563eb") + 2pt)
      // element seg_7
      line((1.902, 0.618), (1.176, -1.618), stroke: rgb("#2563eb") + 2pt)
      // element seg_8
      line((1.176, -1.618), (-1.176, -1.618), stroke: rgb("#2563eb") + 2pt)
      // element seg_9
      line((-1.176, -1.618), (-1.902, 0.618), stroke: rgb("#2563eb") + 2pt)
      // element seg_10
      line((-1.902, 0.618), (0, 2), stroke: rgb("#2563eb") + 2pt)
      // element seg_11
      line((0, 2), (1.176, -1.618), stroke: (paint: rgb("#b65a00"), thickness: 2pt, dash: "dotted"))
      // element seg_12
      line((1.176, -1.618), (-1.902, 0.618), stroke: (paint: rgb("#b65a00"), thickness: 2pt, dash: "dotted"))
      // element seg_13
      line((-1.902, 0.618), (1.902, 0.618), stroke: (paint: rgb("#b65a00"), thickness: 2pt, dash: "dotted"))
      // element seg_14
      line((1.902, 0.618), (-1.176, -1.618), stroke: (paint: rgb("#b65a00"), thickness: 2pt, dash: "dotted"))
      // element seg_15
      line((-1.176, -1.618), (0, 2), stroke: (paint: rgb("#b65a00"), thickness: 2pt, dash: "dotted"))
      // element pt_1
      circle((0, 2), radius: 0.059, fill: rgb("#000000"), stroke: none)
      // element pt_2
      circle((1.902, 0.618), radius: 0.059, fill: rgb("#000000"), stroke: none)
      // element pt_3
      circle((1.176, -1.618), radius: 0.059, fill: rgb("#000000"), stroke: none)
      // element pt_4
      circle((-1.176, -1.618), radius: 0.059, fill: rgb("#000000"), stroke: none)
      // element pt_5
      circle((-1.902, 0.618), radius: 0.059, fill: rgb("#000000"), stroke: none)
    }))))
  })
  ]
  
  Les deux points reliés en bleu à un même point sont ses deux voisins sur le pentagone. Ils ne sont pas voisins l'un de l'autre, donc ils sont reliés en orange : il n'y a pas de triangle bleu.
  
  Les deux points reliés en orange à un même point sont les extrémités du côté opposé. Ils sont voisins, donc ils sont reliés en bleu : il n'y a pas de triangle orange.
  
  *Aucun groupe de trois personnes n'est uni : cinq personnes ne suffisent pas.*]
  #ubu-item(numbering("1)", 3), w: "1)")[On choisit une personne A, reliée aux $9$ autres. Si A avait au plus $3$ amis et au plus $5$ inconnus, il n'y aurait que $8$ autres personnes au plus : c'est impossible. Donc A a au moins $4$ amis ou au moins $6$ inconnus.
  
  *A a au moins *$4$* amis.* On prend quatre d'entre eux. Si deux de ces personnes sont amies, elles forment avec A trois personnes amies deux à deux. Sinon, ce sont quatre personnes inconnues deux à deux.
  
  *A a au moins *$6$* inconnus.* On prend six d'entre eux. D'après la question 1), il y a parmi eux trois personnes amies deux à deux, et c'est terminé, ou trois personnes inconnues deux à deux. Dans ce dernier cas, on ajoute A, qui est inconnue de ces trois personnes : on obtient quatre personnes inconnues deux à deux.
  
  *Le résultat est démontré dans tous les cas.*]
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #ubu-item(numbering("1)", 4), w: "1)", tete: [*Un groupe donné.* Les traits qui relient $10$ personnes correspondent aux paires de personnes : il y en a $binom(10, 2)=45$. Les lancers sont indépendants, donc ces $45$ traits sont tous bleus avec la probabilité $display(frac(1, 2^(45)))$, et tous orange avec la même probabilité. Ces deux évènements sont incompatibles. La probabilité que le groupe soit uni est donc :])[$ frac(1, 2^(45))+frac(1, 2^(45))=frac(2, 2^(45))=frac(1, 2^(44)) $
  
  #place(left, layout(r => [#metadata(r.width) <ubu-coupure>]))
  #context block(width: 100%, sticky: ubu-colle())[
  *Tous les groupes.* Il y a $binom(100, 10)$ groupes de $10$ personnes. La probabilité que l'un au moins soit uni est inférieure ou égale à la somme de leurs probabilités :
  ]
  
  $ frac(17 thin 310 thin 309 thin 456 thin 440, 2^(44)) approx 0","984 $
  
  *Conclusion.* Cette probabilité est strictement inférieure à $1$. L'évènement contraire, « aucun groupe de $10$ personnes n'est uni », a donc une probabilité non nulle : au moins un tirage le réalise. *L'assemblée cherchée existe.*
  
  *On n'a pourtant trouvé aucun exemple* : la preuve garantit qu'il en existe un, sans le montrer.]
]
]



