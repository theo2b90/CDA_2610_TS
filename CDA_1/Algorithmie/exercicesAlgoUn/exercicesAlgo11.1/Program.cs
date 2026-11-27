using System.Reflection.Metadata;

namespace exercicesAlgo11._1
{
    internal class Program
    {
        static void Main(string[] args)
        {
            double nombre;
            double i = 2;
            double modulo;

            Console.WriteLine("Saisir le nombre pour savoir s il est premier");
            nombre = double.Parse(Console.ReadLine());
            
            do
            {
               modulo = nombre % i;
                i++;

            }while (modulo != 0 && i < nombre);

            if (modulo != 0){
                Console.WriteLine($"le nombre " + nombre + " est premier");
            }
            else { 
                Console.WriteLine($"le nombre " + nombre + " n'est pas premier"); }
        }
    }
}