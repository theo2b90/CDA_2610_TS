namespace exercicesAlgoUn
{
    internal class Program
    {
        static void Main(string[] args)
        {
            double premierNombre;
            double secondNombre;
            double moyenne;

            Console.WriteLine("Choisissez un premier nombre");
            premierNombre = double.Parse(Console.ReadLine());

            Console.WriteLine("Choisissez un second nombre");
            secondNombre = double.Parse(Console.ReadLine());

            moyenne = (premierNombre + secondNombre) / 2;

            Console.WriteLine("La moyenne est de " + moyenne);
            
        }
    }
}
