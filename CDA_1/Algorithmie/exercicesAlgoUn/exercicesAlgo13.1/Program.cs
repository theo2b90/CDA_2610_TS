namespace exercicesAlgo13._1
{
    internal class Program
    {
        static void Main(string[] args)
        {
            int i = 0;
            int j = 0;
            double choix;
            double nbComparer;
            int nbValeursTableau;

            Console.WriteLine("Donnez le nombre de valeurs que vous voulez assigner au tableau");
            nbValeursTableau = int.Parse(Console.ReadLine());
            double[] nbCroissant = new double[nbValeursTableau];

            do
            {
                
                Console.WriteLine($"Donnez la valeur {i+1} au tableau");
                nbCroissant[i] = double.Parse(Console.ReadLine());
                i++;

            }
            while (i < nbValeursTableau);

            Console.WriteLine("Choisissez la valeur à comparer");
            nbComparer = double.Parse(Console.ReadLine());

            do
            {
                j++;
            } while (nbComparer != nbCroissant[j]);

            Console.WriteLine($"Le numéro d'index du nombre à comparer {nbComparer} est {j}");

        }
    }
}
