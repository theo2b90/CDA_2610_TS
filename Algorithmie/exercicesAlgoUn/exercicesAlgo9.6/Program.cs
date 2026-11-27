namespace exercicesAlgo9._6
{
    internal class Program
    {
        static void Main(string[] args)
        {
            double valeura;
            double valeurb;
            double valeurx;


            Console.WriteLine("Donnez la valeur du nombre a");
            valeura = double.Parse(Console.ReadLine());

            Console.WriteLine("Donnez la valeur du nombre b");
            valeurb = double.Parse(Console.ReadLine());

            if (valeura == 0 && valeurb == 0)
            {
                Console.WriteLine("Equation indeterminee");
            }
            else if (valeura == 0 && valeurb != 0)
            {
                Console.WriteLine("Equation impossible");
            }
            else
            {
                valeurx = -valeurb / valeura;
                Console.WriteLine($"x est égal à {valeurx}");
            };
        }
    }
}
