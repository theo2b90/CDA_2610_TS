using System.Linq;

namespace exercicesAlgo13._4
{
    internal class Program
    {
        static void Main(string[] args)
        {
            
            int j = 0;
            int i = 0;
           
            int valeurTableau;
              

            Console.WriteLine("Donnez le nombre de valeurs que vous voulez assigner au tableau");
            valeurTableau = int.Parse(Console.ReadLine());
            int [] tableauX = new int[valeurTableau];

            for (int h = 0; h < valeurTableau; h++)
            {
                Console.WriteLine($"Donnez la valeur {h+1} au tableau");
                tableauX[h] = int.Parse(Console.ReadLine());
            }

            AfficherTableau(tableauX);


            for (i = 0; i < tableauX.Length-1; i++)
            {
                //recherche du plus petit
                int valeurMin = tableauX[i];
                int indexMin = i;

                for (j = i; j < valeurTableau; j++)
                {
                    if (tableauX[j] < valeurMin)
                    {
                        valeurMin = tableauX[j];
                        indexMin = j;
                    }
                }

                //permutation

                tableauX[indexMin] = tableauX[i];
                tableauX[i] = valeurMin;

            }

            AfficherTableau(tableauX);
            Console.ReadKey();


        }

        static void AfficherTableau(int [] _data)
        {

            Console.Write("[ ");
            for (int i = 0; i < _data.Length; i++)
            {
                if (i < _data.Length - 1)
                { Console.Write(_data[i] + ", "); }
                else { Console.Write(_data[i] + " "); }
            }

            Console.Write("]");

        }
    }
}
