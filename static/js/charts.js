let gastos_per_categoria_abierta = JSON.parse(document.getElementById('gastos_per_categoria_abierta').textContent);
let gastos_per_categoria_cerrada = JSON.parse(document.getElementById('gastos_per_categoria_cerrada').textContent);
let gastos_per_categoria_finalizada = JSON.parse(document.getElementById('gastos_per_categoria_finalizada').textContent);
let licitaciones_per_categoria = JSON.parse(document.getElementById('licitaciones_per_categoria').textContent);
let licitaciones_per_categoria_abierta = JSON.parse(document.getElementById('licitaciones_per_categoria_abierta').textContent);
let licitaciones_per_categoria_cerrada = JSON.parse(document.getElementById('licitaciones_per_categoria_cerrada').textContent);
let licitaciones_per_categoria_finalizada = JSON.parse(document.getElementById('licitaciones_per_categoria_finalizada').textContent);
var options = {
  series: [
    {
      name: 'ABIERTA',
      data: Object.values(gastos_per_categoria_abierta)
    },
    {
      name: 'CERRADA',
      data: Object.values(gastos_per_categoria_cerrada)
    },
    {
      name: 'FINALIZADA',
      data: Object.values(gastos_per_categoria_finalizada)
    }
  ],
  legend: {
    position: 'top',
    horizontalAlign: 'center',
    fontSize: '14px',
    markers: {
      size: 10,
      shape: "square",
    }
  },
  chart: {
    type: 'bar',
    height: 350
  },
  plotOptions: {
    bar: {
      horizontal: false,
      columnWidth: '55%',
      endingShape: 'rounded'
    },
  },
  dataLabels: {
    enabled: false
  },
  colors: ['#34D399', '#FCD34D', '#FB923C'],
  xaxis: {
    categories: Object.keys(licitaciones_per_categoria)
  },
  yaxis: {
    title: {
      text: '$ (Gastos por Categoría)'
    }
  },
  fill: {
    opacity: 1
  },
  tooltip: {
    style: {
      fontSize: '12px',
    },
    y: {
      formatter: function (val, { seriesIndex, dataPointIndex ,w }) {

        // return "$ " + w.config.series[seriesIndex].name
        if (w.config.series[seriesIndex].name == "ABIERTA") {
          return "$" + val + ` (${licitaciones_per_categoria_abierta[w.config.xaxis.categories[dataPointIndex]]})`
        } else if (w.config.series[seriesIndex].name == "CERRADA") {
          return "$" + val + ` (${licitaciones_per_categoria_cerrada[w.config.xaxis.categories[dataPointIndex]]})`
        } else {
          return "$" + val + ` (${licitaciones_per_categoria_finalizada[w.config.xaxis.categories[dataPointIndex]]})`
        }
      }
    }
  },
  responsive: [{
    breakpoint: 300,
    options: {
      chart: {
        type: "bar",
        height: 800,
      },
      plotOptions: {
        bar: {
          horizontal: true,
        },
      },
    },
  }],
};

var options_pie = {
  series: Object.values(licitaciones_per_categoria),
  chart: {
    type: 'donut',
  },
  labels: Object.keys(licitaciones_per_categoria),

  plotOptions: {
    pie: {
      donut: {
        labels: {
          show: true,
          name: {
            show: true,
            fontSize: '22px',
            fontFamily: 'Helvetica, Arial, sans-serif',
            fontWeight: 600,
            color: undefined,
            offsetY: -10,
            formatter: function (val) {
              return val
            }
          },
          total: {
            show: true,
          },
          value: {
            show: true,
            fontSize: '16px',
            fontFamily: 'Helvetica, Arial, sans-serif',
            fontWeight: 400,
            color: undefined,
            offsetY: 16,
            formatter: function (val) {
              return val
            }
          }
        }
      }
    },
  }

};

var chart = new ApexCharts(document.querySelector("#chart"), options);
chart.render();
var chart2 = new ApexCharts(document.querySelector("#chart2"), options_pie);
chart2.render();

function handleClick() {
  let gastos_per_categoria_abierta = JSON.parse(document.getElementById('gastos_per_categoria_abierta').textContent);
  let gastos_per_categoria_cerrada = JSON.parse(document.getElementById('gastos_per_categoria_cerrada').textContent);
  let gastos_per_categoria_finalizada = JSON.parse(document.getElementById('gastos_per_categoria_finalizada').textContent);
  let licitaciones_per_categoria = JSON.parse(document.getElementById('licitaciones_per_categoria').textContent);
  let licitaciones_per_categoria_abierta = JSON.parse(document.getElementById('licitaciones_per_categoria_abierta').textContent);
  let licitaciones_per_categoria_cerrada = JSON.parse(document.getElementById('licitaciones_per_categoria_cerrada').textContent);
  let licitaciones_per_categoria_finalizada = JSON.parse(document.getElementById('licitaciones_per_categoria_finalizada').textContent);
  chart.updateOptions({
    series: [
      {
        name: 'ABIERTA',
        data: Object.values(gastos_per_categoria_abierta)
      },
      {
        name: 'CERRADA',
        data: Object.values(gastos_per_categoria_cerrada)
      },
      {
        name: 'FINALIZADA',
        data: Object.values(gastos_per_categoria_finalizada)
      }
    ],
    xaxis: {
      categories: Object.keys(licitaciones_per_categoria)
    },
    tooltip: {
      style: {
        fontSize: '12px',
      },
      y: {
        formatter: function (val, { seriesIndex, dataPointIndex, w }) {
          if (w.config.series[seriesIndex].name == "ABIERTA") {
            return "$" + val + ` (${licitaciones_per_categoria_abierta[w.config.xaxis.categories[dataPointIndex]]})`
          } else if (w.config.series[seriesIndex].name == "CERRADA") {
            return "$" + val + ` (${licitaciones_per_categoria_cerrada[w.config.xaxis.categories[dataPointIndex]]})`
          } else {
            return "$" + val + ` (${licitaciones_per_categoria_finalizada[w.config.xaxis.categories[dataPointIndex]]})`

          }
        }
      }
    }
  })
  chart2.updateOptions({
    series: Object.values(licitaciones_per_categoria),
    labels: Object.keys(licitaciones_per_categoria)
  })
}
