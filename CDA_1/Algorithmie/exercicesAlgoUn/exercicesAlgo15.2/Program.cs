using System.Net.NetworkInformation;

namespace exercicesAlgo15._2
{
    internal class Program
    {
        static void Main(string[] args)
        {

            static double factorielCalculator(double nbChoisis)
            {
                double turnResult;   

                if (nbChoisis == 1)
                {
                    turnResult = 1;
                }
                else 
                {
                   turnResult = factorielCalculator(nbChoisis - 1) * nbChoisis;
                }
                
                return turnResult;

            }

            Console.WriteLine(factorielCalculator(5));
            
        }
    }
}
