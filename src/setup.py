from setuptools import setup
import setup_translate

pkg = 'Extensions.fstabEditor'
setup(name='enigma2-plugin-extensions-fstabeditor',
       version='3.0',
       description='Editor for fstab',
       package_dir={pkg: 'fstabEditor'},
       packages=[pkg],
       package_data={pkg: ['images/*.png', '*.png', '*.xml', 'locale/*/LC_MESSAGES/*.mo', 'blue.png', 'exit.png', 'fstabEditor.png', 'green.png', 'ok.png', 'red.png', 'yellow.png', 'maintainer.info']},
       cmdclass=setup_translate.cmdclass,  # for translation
      )
