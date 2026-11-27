namespace exercicesAlgo9._3
{
    internal class Program
    {
        static void Main(string[] args)
        {
            double annee;

            Console.WriteLine("Donnez l'année");
            annee = double.Parse(Console.ReadLine());

            if ((annee % 4 != 0) || (annee % 4 == 0 && annee % 100 == 0 && annee % 400 != 0))
            {
                Console.WriteLine("Annee non bisextile");
            }
            else
            {
                Console.WriteLine("Annee bisextile");
            }

        }
    }
}
