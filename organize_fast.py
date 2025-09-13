import json
import os
import shutil

# המיפוי המלא והמהיר
product_names = {
    0: 'koh-phi-phi-clear',
    1: 'bangkok-renew', 
    2: 'pai-neck',
    3: 'chang-mai-spf',
    4: 'chang-rai-foam',
    5: 'krabi-fade',
    6: 'khao-sok-relax',
    7: 'ko-pha-ngan-hydrate',
    8: 'ko-chang-acurenew',
    9: 'ko-samui-skin-tight',
    10: 'thai-glow-serum',
    11: 'koh-phi-phi-clear',  # זהה למוצר 0
    12: 'MIX'
}

# כל המיפוי שלך
mapping_data = {
    '2025-08-09 18.33.39.jpg': 12, '2025-08-09 18.40.32.jpg': 5, '2025-08-09 18.43.46.jpg': 7, '2025-08-09 18.43.49.jpg': 7, '2025-08-09 18.43.50.jpg': 7, '2025-08-09 18.42.06.jpg': 3, '2025-08-09 18.42.08.jpg': 3, '2025-08-09 18.42.55.jpg': 6, '2025-08-09 18.42.56.jpg': 6, '2025-08-09 18.44.28.jpg': 1, '2025-08-09 18.44.31.jpg': 1, '2025-08-09 18.44.32.jpg': 1, '2025-08-09 18.44.33.jpg': 1, '2025-08-09 18.45.15.jpg': 8, '2025-08-09 18.45.17.jpg': 8, '2025-08-09 18.45.18.jpg': 8, '2025-08-09 18.45.31.jpg': 8, '2025-08-09 18.46.02.jpg': 9, '2025-08-09 18.46.11.jpg': 9, '2025-08-09 18.47.24.jpg': 0, '2025-08-09 18.47.29.jpg': 0, '2025-08-09 18.47.37.jpg': 0, '2025-08-09 18.48.09.jpg': 12, '2025-08-09 18.48.11.jpg': 12, '2025-08-09 18.48.27.jpg': 12, '2025-08-09 18.48.29.jpg': 12, '2025-08-09 18.48.40.jpg': 12, '2025-08-09 18.48.42.jpg': 12, '2025-08-09 18.48.52.jpg': 12, '2025-08-09 18.48.55.jpg': 12, '2025-08-09 18.49.03.jpg': 12, '2025-08-09 18.49.05.jpg': 12, '2025-08-09 18.51.05.jpg': 12, '2025-08-09 18.51.34.jpg': 12, '2025-08-09 18.52.33.jpg': 12, '2025-08-09 18.52.41.jpg': 12, '2025-08-09 18.53.12.jpg': 12, '2025-08-09 18.53.17.jpg': 12, '2025-08-09 18.53.31.jpg': 12, '2025-08-09 18.53.35.jpg': 12, '2025-08-09 18.53.38.jpg': 12, '2025-08-09 18.53.49.jpg': 12, '2025-08-09 18.54.05.jpg': 8, '2025-08-09 18.54.15.jpg': 8, '2025-08-09 18.54.32.jpg': 9, '2025-08-09 18.54.39.jpg': 9, '2025-08-09 18.55.11.jpg': 2, '2025-08-09 18.55.19.jpg': 2, '2025-08-09 18.55.22.jpg': 12, '2025-08-09 18.56.38.jpg': 12, '2025-08-09 18.57.19.jpg': 12, '2025-08-09 18.57.55.jpg': 6, '2025-08-09 18.57.58.jpg': 6, '2025-08-09 18.58.15.jpg': 3, '2025-08-09 18.58.28.jpg': 7, '2025-08-09 18.58.52.jpg': 7, '2025-08-09 18.59.00.jpg': 7, '2025-08-09 18.59.01.jpg': 7, '2025-08-09 18.59.03.jpg': 7, '2025-08-09 18.59.05.jpg': 7, '2025-08-09 18.59.18.jpg': 0, '2025-08-09 18.59.29.jpg': 0, '2025-08-09 18.59.37.jpg': 0, '2025-08-09 18.59.51.jpg': 0, '2025-08-09 18.59.55.jpg': 0, '2025-08-09 19.00.49.jpg': 8, '2025-08-09 19.00.54.jpg': 8, '2025-08-09 19.00.31.jpg': 8, '2025-08-09 19.01.05.jpg': 8, '2025-08-09 19.01.08.jpg': 8, '2025-08-09 19.01.10.jpg': 8, '2025-08-09 19.01.19.jpg': 8, '2025-08-09 19.01.22.jpg': 8, '2025-08-09 19.01.30.jpg': 8, '2025-08-09 19.01.32.jpg': 9, '2025-08-09 19.01.47.jpg': 1, '2025-08-09 19.01.49.jpg': 1, '2025-08-09 19.02.03.jpg': 1, '2025-08-09 19.02.04.jpg': 1, '2025-08-09 19.02.33.jpg': 5, '2025-08-09 19.02.34.jpg': 5, '2025-08-09 19.02.39.jpg': 5, '2025-08-09 19.02.39-1.jpg': 5, '2025-08-09 19.02.52.jpg': 5, '2025-08-09 19.02.56.jpg': 5, '2025-08-09 19.02.57.jpg': 5, '2025-08-09 19.03.08.jpg': 2, '2025-08-09 19.03.10.jpg': 2, '2025-08-09 19.03.31.jpg': 2, '2025-08-09 19.03.33.jpg': 2, '2025-08-09 19.03.36.jpg': 2, '2025-08-09 19.04.09.jpg': 11, '2025-08-09 19.04.12.jpg': 11, '2025-08-09 19.04.13.jpg': 11, '2025-08-09 19.04.14.jpg': 11, '2025-08-09 19.04.27.jpg': 12, '2025-08-09 19.04.37.jpg': 12, '2025-08-09 19.04.39.jpg': 12, '2025-08-09 19.04.46.jpg': 12, '2025-08-09 19.06.04.jpg': 12, '2025-08-09 19.08.02.jpg': 12, '2025-08-09 19.08.08.jpg': 6, '2025-08-09 19.08.32.jpg': 3, '2025-08-09 19.08.56.jpg': 2, '2025-08-09 19.09.01.jpg': 2, '2025-08-09 19.09.17.jpg': 0, '2025-08-09 19.09.43.jpg': 8, '2025-08-09 19.10.06.jpg': 7, '2025-08-09 19.10.30.jpg': 1, '2025-08-09 19.10.52.jpg': 9, '2025-08-09 19.11.11.jpg': 5, '2025-08-09 19.11.14.jpg': 5, '2025-08-09 19.11.40.jpg': 4, 'DSC_0586.JPG': 2, 'DSC_0587.JPG': 2, 'DSC_0589.JPG': 2, 'DSC_0590.JPG': 3, 'DSC_0591.JPG': 3, 'DSC_0592.JPG': 3, 'DSC_0593.JPG': 9, 'DSC_0594.JPG': 8, 'DSC_0595.JPG': 0, 'DSC_0596.JPG': 0, 'DSC_0597.JPG': 6, 'DSC_0598.JPG': 1, 'DSC_0599.JPG': 4, 'DSC_0600.JPG': 11, 'DSC_0601.JPG': 11, 'DSC_0602.JPG': 12, 'DSC_0603.JPG': 12, 'DSC_0604.JPG': 12, 'DSC_0605.JPG': 12, 'DSC_0606.JPG': 12, 'DSC_0607.JPG': 12, 'DSC_0608.JPG': 12, 'DSC_0609.JPG': 12, 'DSC_0610.JPG': 12, 'DSC_0615.JPG': 6, 'DSC_0616.JPG': 6, 'DSC_0617.JPG': 6, 'DSC_0618.JPG': 6, 'DSC_0619.JPG': 6, 'DSC_0620.JPG': 5, 'DSC_0621.JPG': 9, 'DSC_0622.JPG': 9, 'DSC_0623.JPG': 9, 'DSC_0624.JPG': 9, 'DSC_0625.JPG': 9, 'DSC_0626.JPG': 9, 'DSC_0627.JPG': 1, 'DSC_0628.JPG': 1, 'DSC_0629.JPG': 1, 'DSC_0630.JPG': 1, 'DSC_0631.JPG': 1, 'DSC_0632.JPG': 4, 'DSC_0633.JPG': 4, 'DSC_0634.JPG': 4, 'DSC_0635.JPG': 4, 'DSC_0636.JPG': 4, 'DSC_0637.JPG': 8, 'DSC_0638.JPG': 8, 'DSC_0639.JPG': 8, 'DSC_0640.JPG': 8, 'DSC_0641.JPG': 8, 'DSC_0642.JPG': 0, 'DSC_0643.JPG': 0, 'DSC_0644.JPG': 0, 'DSC_0645.JPG': 0, 'DSC_0646.JPG': 0, 'DSC_0647.JPG': 11, 'DSC_0648.JPG': 11, 'DSC_0649.JPG': 11, 'DSC_0650.JPG': 11, 'DSC_0651.JPG': 11, 'DSC_0652.JPG': 4, 'DSC_0653.JPG': 3, 'DSC_0654.JPG': 3, 'DSC_0655.JPG': 3, 'DSC_0656.JPG': 2, 'DSC_0657.JPG': 2, 'DSC_0658.JPG': 2, 'DSC_0659.JPG': 2, 'DSC_0660.JPG': 2, 'DSC_0661.JPG': 2, 'DSC_0662.JPG': 12, 'DSC_0663.JPG': 12, 'DSC_0664.JPG': 4, 'DSC_0665.JPG': 4, 'DSC_0666.JPG': 11, 'DSC_0667.JPG': 11, 'DSC_0668.JPG': 11, 'DSC_0669.JPG': 4, 'DSC_0670.JPG': 4, 'DSC_0671.JPG': 12, 'DSC_0672.JPG': 12, 'DSC_0673.JPG': 9, 'DSC_0674.JPG': 9, 'DSC_0675.JPG': 9, 'DSC_0676.JPG': 2, 'DSC_0677.JPG': 2, 'DSC_0678.JPG': 3, 'DSC_0679.JPG': 3, 'DSC_0681.JPG': 6, 'DSC_0682.JPG': 6, 'DSC_0683.JPG': 2, 'DSC_0684.JPG': 2, 'DSC_0685.JPG': 3, 'DSC_0686.JPG': 3, 'DSC_0687.JPG': 9, 'DSC_0688.JPG': 9, 'DSC_0689.JPG': 9, 'DSC_0690.JPG': 9, 'DSC_0691.JPG': 5, 'DSC_0692.JPG': 5, 'DSC_0693.JPG': 5, 'DSC_0694.JPG': 8, 'DSC_0700.JPG': 1, 'DSC_0702.JPG': 1, 'DSC_0703.JPG': 1, 'DSC_0704.JPG': 0, 'DSC_0705.JPG': 0, 'DSC_0706.JPG': 0, 'DSC_0707.JPG': 4, 'DSC_0708.JPG': 4, 'DSC_0709.JPG': 11, 'DSC_0710.JPG': 11, 'DSC_0711.JPG': 11, 'DSC_0717.JPG': 3, 'DSC_0718.JPG': 3, 'DSC_0719.JPG': 3, 'DSC_0720.JPG': 3, 'DSC_0721.JPG': 3, 'DSC_0722.JPG': 3, 'DSC_0725.JPG': 5, 'DSC_0726.JPG': 5, 'DSC_0728.JPG': 1, 'DSC_0729.JPG': 1, 'DSC_0730.JPG': 1, 'DSC_0731.JPG': 1, 'DSC_0732.JPG': 6, 'DSC_0733.JPG': 6, 'DSC_0734.JPG': 6, 'DSC_0735.JPG': 6, 'DSC_0736.JPG': 6, 'DSC_0737.JPG': 6, 'DSC_0738.JPG': 6, 'DSC_0739.JPG': 6, 'DSC_0740.JPG': 2, 'DSC_0741.JPG': 2, 'DSC_0742.JPG': 2, 'DSC_0743.JPG': 2, 'DSC_0744.JPG': 2, 'DSC_0745.JPG': 2, 'DSC_0746.JPG': 2, 'DSC_0747.JPG': 2, 'DSC_0748.JPG': 0, 'DSC_0749.JPG': 0, 'DSC_0750.JPG': 0, 'DSC_0751.JPG': 0, 'DSC_0752.JPG': 0, 'DSC_0753.JPG': 0, 'DSC_0754.JPG': 0, 'DSC_0755.JPG': 9, 'DSC_0756.JPG': 9, 'DSC_0757.JPG': 9, 'DSC_0758.JPG': 9, 'DSC_0759.JPG': 9, 'DSC_0760.JPG': 9, 'DSC_0761.JPG': 9, 'DSC_0762.JPG': 8, 'DSC_0763.JPG': 8, 'DSC_0764.JPG': 8, 'DSC_0765.JPG': 8, 'DSC_0766.JPG': 8, 'DSC_0767.JPG': 8, 'DSC_0768.JPG': 8, 'DSC_0769.JPG': 8, 'DSC_0770.JPG': 8, 'DSC_0771.JPG': 11, 'DSC_0772.JPG': 11, 'DSC_0773.JPG': 11, 'DSC_0774.JPG': 11, 'DSC_0775.JPG': 11, 'DSC_0776.JPG': 11, 'DSC_0777.JPG': 4, 'DSC_0778.JPG': 4, 'DSC_0779.JPG': 4, 'DSC_0780.JPG': 4, 'DSC_0781.JPG': 4, 'DSC_0782.JPG': 4, 'DSC_0783.JPG': 5, 'DSC_0784.JPG': 5, 'DSC_0785.JPG': 4, 'DSC_0786.JPG': 4, 'DSC_0787.JPG': 11, 'DSC_0788.JPG': 11, 'DSC_0789.JPG': 8, 'DSC_0790.JPG': 8, 'DSC_0791.JPG': 4, 'DSC_0792.JPG': 4, 'DSC_0793.JPG': 6, 'DSC_0794.JPG': 6, 'DSC_0795.JPG': 5, 'DSC_0796.JPG': 5, 'DSC_0797.JPG': 3, 'DSC_0798.JPG': 3, 'DSC_0799.JPG': 3, 'DSC_0800.JPG': 9, 'DSC_0801.JPG': 9, 'DSC_0802.JPG': 9, 'DSC_0803.JPG': 1, 'DSC_0804.JPG': 1, 'DSC_0805.JPG': 1, 'DSC_0806.JPG': 2, 'DSC_0807.JPG': 2, 'DSC_0808.JPG': 2, 'DSC_0809.JPG': 0, 'DSC_0810.JPG': 0, 'DSC_0811.JPG': 0, 'DSC_0812.JPG': 0, 'DSC_0813.JPG': 1, 'DSC_0814.JPG': 1, 'DSC_0815.JPG': 1, 'DSC_0816.JPG': 2, 'DSC_0817.JPG': 2, 'DSC_0818.JPG': 2, 'DSC_0819.JPG': 2, 'DSC_0820.JPG': 2, 'DSC_0821.JPG': 5, 'DSC_0822.JPG': 8, 'DSC_0823.JPG': 8, 'DSC_0824.JPG': 6, 'DSC_0825.JPG': 6, 'DSC_0826.JPG': 3, 'DSC_0827.JPG': 3, 'DSC_0828.JPG': 0, 'DSC_0829.JPG': 0, 'DSC_0830.JPG': 1, 'DSC_0831.JPG': 1, 'DSC_0832.JPG': 9, 'DSC_0835.JPG': 4, 'DSC_0836.JPG': 11, 'DSC_0837.JPG': 11, 'DSC_0838.JPG': 11, 'DSC_0839.JPG': 12, 'DSC_0840.JPG': 12, 'DSC_0841.JPG': 0, 'DSC_0842.JPG': 0, 'DSC_0843.JPG': 0, 'DSC_0844.JPG': 0, 'DSC_0845.JPG': 0, 'DSC_0846.JPG': 1, 'DSC_0847.JPG': 1, 'DSC_0848.JPG': 1, 'DSC_0849.JPG': 1, 'DSC_0850.JPG': 1, 'DSC_0851.JPG': 9, 'DSC_0853.JPG': 9, 'DSC_0854.JPG': 9, 'DSC_0855.JPG': 9, 'DSC_0856.JPG': 9, 'DSC_0857.JPG': 3, 'DSC_0858.JPG': 3, 'DSC_0859.JPG': 3, 'DSC_0860.JPG': 3, 'DSC_0861.JPG': 3, 'DSC_0862.JPG': 5, 'DSC_0863.JPG': 5, 'DSC_0864.JPG': 5, 'DSC_0865.JPG': 5, 'DSC_0866.JPG': 5, 'DSC_0867.JPG': 5, 'DSC_0868.JPG': 6, 'DSC_0869.JPG': 6, 'DSC_0870.JPG': 6, 'DSC_0871.JPG': 6, 'DSC_0872.JPG': 6, 'DSC_0873.JPG': 6, 'DSC_0874.JPG': 6, 'DSC_0875.JPG': 2, 'DSC_0876.JPG': 2, 'DSC_0877.JPG': 2, 'DSC_0878.JPG': 2, 'DSC_0879.JPG': 2, 'DSC_0880.JPG': 2, 'DSC_0881.JPG': 8, 'DSC_0882.JPG': 8, 'DSC_0883.JPG': 8, 'DSC_0885.JPG': 8, 'DSC_0886.JPG': 8, 'DSC_0887.JPG': 12, 'DSC_0888.JPG': 12, 'DSC_0889.JPG': 12, 'DSC_0890.JPG': 12, 'DSC_0891.JPG': 12, 'DSC_0892.JPG': 12, 'DSC_0893.JPG': 12, 'DSC_0894.JPG': 12, 'DSC_0895.JPG': 12, 'DSC_0896.JPG': 12, 'DSC_0897.JPG': 12, 'DSC_0898.JPG': 12, 'DSC_0899.JPG': 12, 'DSC_0900.JPG': 12, 'DSC_0901.JPG': 12, 'DSC_0902.JPG': 12, 'DSC_0903.JPG': 12, 'DSC_0904.JPG': 12, 'DSC_0905.JPG': 12, 'DSC_0906.JPG': 12, 'DSC_0907.JPG': 12, 'DSC_0908.JPG': 12, 'DSC_0909.JPG': 12, 'DSC_0910.JPG': 4, 'DSC_0911.JPG': 5, 'DSC_0912.JPG': 5, 'DSC_0913.JPG': 5, 'DSC_0914.JPG': 5, 'DSC_0915.JPG': 2, 'DSC_0916.JPG': 3, 'DSC_0917.JPG': 4, 'DSC_0918.JPG': 5, 'DSC_0919.JPG': 6, 'DSC_0920.JPG': 3, 'DSC_0921.JPG': 3, 'DSC_0922.JPG': 3, 'DSC_0923.JPG': 3, 'DSC_0924.JPG': 3, 'DSC_0925.JPG': 6, 'DSC_0926.JPG': 6, 'DSC_0927.JPG': 6, 'DSC_0928.JPG': 1, 'DSC_0929.JPG': 1, 'DSC_0930.JPG': 1, 'DSC_0931.JPG': 1, 'DSC_0932.JPG': 1, 'DSC_0933.JPG': 1, 'DSC_0934.JPG': 3, 'DSC_0935.JPG': 3, 'DSC_0936.JPG': 3, 'DSC_0938.JPG': 9, 'DSC_0939.JPG': 9, 'DSC_0940.JPG': 9, 'DSC_0941.JPG': 9, 'DSC_0942.JPG': 9, 'DSC_0943.JPG': 9, 'DSC_0944.JPG': 8, 'DSC_0945.JPG': 8, 'DSC_0946.JPG': 8, 'DSC_0947.JPG': 8, 'DSC_0948.JPG': 8, 'DSC_0949.JPG': 8, 'DSC_0950.JPG': 0, 'DSC_0951.JPG': 0, 'DSC_0952.JPG': 0, 'DSC_0953.JPG': 0, 'DSC_0954.JPG': 0, 'DSC_0955.JPG': 0, 'DSC_0956.JPG': 4, 'DSC_0957.JPG': 4, 'DSC_0958.JPG': 4, 'DSC_0959.JPG': 11, 'DSC_0960.JPG': 11, 'DSC_0961.JPG': 11, 'DSC_0962.JPG': 12, 'DSC_0963.JPG': 12, 'DSC_0964.JPG': 12, 'DSC_0965.JPG': 12, 'DSC_0966.JPG': 12, 'DSC_0967.JPG': 12, 'DSC_0968.JPG': 12, 'DSC_0969.JPG': 12, 'DSC_0970.JPG': 12, 'DSC_0971.JPG': 12, 'DSC_0972.JPG': 12, 'DSC_0973.JPG': 12, 'DSC_0974.JPG': 12, 'DSC_0975.JPG': 12, 'DSC_0976.JPG': 12, 'DSC_0977.JPG': 12, 'DSC_0978.JPG': 12, 'DSC_0979.JPG': 12, 'DSC_0980.JPG': 12, 'DSC_0981.JPG': 12, 'DSC_0982.JPG': 12, 'DSC_0983.JPG': 12, 'DSC_0984.JPG': 12, 'DSC_0985.JPG': 12, 'DSC_0986.JPG': 8, 'DSC_0987.JPG': 8, 'DSC_0988.JPG': 8, 'DSC_0989.JPG': 8, 'DSC_0990.JPG': 8, 'DSC_0991.JPG': 8, 'DSC_0992.JPG': 8, 'DSC_0993.JPG': 8, 'DSC_0994.JPG': 4, 'DSC_0995.JPG': 4, 'DSC_0996.JPG': 4, 'DSC_0997.JPG': 4, 'DSC_0998.JPG': 4, 'DSC_0999.JPG': 11, 'DSC_1000.JPG': 11, 'DSC_1001.JPG': 11, 'DSC_1002.JPG': 11, 'DSC_1003.JPG': 11, 'DSC_1004.JPG': 1, 'DSC_1005.JPG': 1, 'DSC_1006.JPG': 1, 'DSC_1007.JPG': 1, 'DSC_1008.JPG': 1, 'DSC_1009.JPG': 1, 'DSC_1010.JPG': 1, 'DSC_1011.JPG': 1, 'DSC_1012.JPG': 1, 'DSC_1013.JPG': 1, 'DSC_1014.JPG': 1, 'DSC_1015.JPG': 1, 'DSC_1016.JPG': 9, 'DSC_1017.JPG': 9, 'DSC_1018.JPG': 9, 'DSC_1019.JPG': 9, 'DSC_1020.JPG': 9, 'DSC_1021.JPG': 9, 'DSC_1022.JPG': 9, 'DSC_1023.JPG': 9, 'DSC_1024.JPG': 9, 'DSC_1025.JPG': 9, 'DSC_1026.JPG': 0, 'DSC_1027.JPG': 0, 'DSC_1028.JPG': 0, 'DSC_1029.JPG': 0, 'DSC_1030.JPG': 0, 'DSC_1031.JPG': 0, 'DSC_1032.JPG': 0, 'DSC_1033.JPG': 0, 'DSC_1034.JPG': 0, 'DSC_1035.JPG': 0, 'DSC_1036.JPG': 0, 'DSC_1037.JPG': 0, 'DSC_1038.JPG': 3, 'DSC_1039.JPG': 3, 'DSC_1040.JPG': 3, 'DSC_1041.JPG': 3, 'DSC_1042.JPG': 3, 'DSC_1043.JPG': 3, 'DSC_1044.JPG': 3, 'DSC_1045.JPG': 3, 'DSC_1046.JPG': 3, 'DSC_1047.JPG': 3, 'DSC_1048.JPG': 3, 'DSC_1049.JPG': 3, 'DSC_1050.JPG': 5, 'DSC_1051.JPG': 5, 'DSC_1052.JPG': 5, 'DSC_1053.JPG': 5, 'DSC_1054.JPG': 5, 'DSC_1055.JPG': 5, 'DSC_1056.JPG': 5, 'DSC_1057.JPG': 5, 'DSC_1058.JPG': 5, 'DSC_1059.JPG': 5, 'DSC_1060.JPG': 6, 'DSC_1061.JPG': 6, 'DSC_1062.JPG': 6, 'DSC_1063.JPG': 6, 'DSC_1064.JPG': 6, 'DSC_1065.JPG': 6, 'DSC_1066.JPG': 6, 'DSC_1067.JPG': 6, 'DSC_1068.JPG': 6, 'DSC_1069.JPG': 6, 'DSC_1070.JPG': 6, 'DSC_1071.JPG': 6, 'DSC_1072.JPG': 6, 'DSC_1073.JPG': 2, 'DSC_1074.JPG': 2, 'DSC_1075.JPG': 2, 'DSC_1076.JPG': 2, 'DSC_1077.JPG': 2, 'DSC_1078.JPG': 2, 'DSC_1079.JPG': 2, 'DSC_1080.JPG': 2, 'DSC_1081.JPG': 2, 'DSC_1082.JPG': 2, 'DSC_1083.JPG': 2, 'DSC_1084.JPG': 2, 'DSC_1085.JPG': 2, 'DSC_1086.JPG': 2, 'DSC_1087.JPG': 2
}

# יצירת ספריות
for product_id, product_name in product_names.items():
    if product_id != 11:  # לא יוצרים כפילות
        dir_path = f'images/{product_name}'
        if not os.path.exists(dir_path):
            os.makedirs(dir_path)

print(f'Moving {len(mapping_data)} images...')
moved_count = 0
product_counts = {}

for image_name, product_id in mapping_data.items():
    product_name = product_names[product_id]
    
    # אם זה מוצר 11, שמים עם מוצר 0
    if product_id == 11:
        product_name = product_names[0]
    
    source_path = f'images/MIX/{image_name}'
    
    if product_id == 12:
        new_filename = f'LIMORSHAKED_{image_name}'
    else:
        new_filename = f'{product_name}_{image_name}'
    
    target_path = f'images/{product_name}/{new_filename}'
    
    if os.path.exists(source_path):
        shutil.move(source_path, target_path)
        moved_count += 1
        
        # ספירה
        display_id = product_id if product_id != 11 else 0
        product_counts[display_id] = product_counts.get(display_id, 0) + 1

print(f'✅ Moved {moved_count} images!')
for product_id, count in sorted(product_counts.items()):
    product_name = product_names[product_id]
    print(f'{product_name}: {count} images')










