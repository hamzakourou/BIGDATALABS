package edu.sumpmti;

import java.io.IOException;
import java.nio.file.FileSystem;
import java.nio.file.Path;

public class HDFWrite {
    public static void main(String[] args) throws IOException {
            Configuration conf = new Configuration();
            FileSystem fs = FileSystem.get(conf);
            Path nomcomplet = new Path(args[0]);
            if (! fs.exists(nomcomplet)) {
         FSDataOutputStream outStream = fs.create(nomcomplet);
                 outStream.writeUTF("Bonjour tout le monde !");
                 outStream.writeUTF(args[1]);
                outStream.close();
     }
     fs.close();
    }
}
