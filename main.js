import PromptSync from "prompt-sync";
const prompt = PromptSync();

let personas = [];
const cantidadPersonas = parseInt(prompt("Ingrese la cantidad de personas: "));

const agregarPersona = (cantidad) => {
  for (let i = 1; i <= cantidad; i++) {
    const nombre = prompt(`Nombre de la ${i}° persona: `);
    const edad = parseInt(prompt(`Edad de la ${i}° persona: `));
    const nota = parseFloat(prompt(`Nota de la ${i}° persona: `));
    personas.push([nombre, edad, nota]);
  }
};

const mostrarListaOriginal = () => {
  console.log("\n--- Lista Original ---");
  personas.forEach((p, i) => console.log(`${i + 1}°: ${p[0]}`));
};

const obtenerListaOrdenada = () => {
  const personasOrdenadas = [...personas];

  personasOrdenadas.sort((a, b) => b[2] - a[2]);

  const resultado = personasOrdenadas.map((p) => ({
    nombre: p[0],
    nota: p[2],
  }));

  console.log("\n--- Ranking por Notas ---");
  console.table(resultado); };


const calcularPromedio = (listaPersonas) => {
  if (listaPersonas.length === 0) return 0;

  const notas = listaPersonas.map(p => p[2]);

  const sumaTotal = notas.reduce((acumulado, nota Actual) => acumulado + notaActual, 0);

  return sumaTotal / notas.length;
};
const promedio = calcularPromedio(personas);
console.log(`El promedio de la clase es: ${promedio.toFixed(2)}`);





if (!isNaN(cantidadPersonas) && cantidadPersonas > 0) {
  agregarPersona(cantidadPersonas);
  mostrarListaOriginal();
  obtenerListaOrdenada();
} else {
  console.log("Cantidad no válida.");
}
