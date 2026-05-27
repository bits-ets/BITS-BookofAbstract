mkdir imgs
rm imgs/*
rm *.png
rm *.jpg

# insert first and last ID to download
for (( i=XXX; i<=YYY; i++ ))
do
echo $i
wget https://bioinformatics.it/script/abs.pl?ID=${i}  -O ${i}.pdf
pdfimages -png -all ${i}.pdf ${i}

# remove transparency if necessary
#magick original.png -background white -flatten -alpha off transparent.png      

done

# for multiple images to combine 
#magick 000.jpg 001.png -alpha off -compose copy-opacity -composite 000.png

mv *.png imgs/
mv *.jpg imgs/
