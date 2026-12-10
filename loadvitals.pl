#loadvitals.pl:provides table of the normal range of pediatric vitals
#Copyright (C) 1999 by John J. Welch
#This program is free software; you can redistribute it and/or
#modify it under the terms of version 2 of the the GNU General Public
#License as published by the Free Software Foundation.  This program is
#distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY;
#without even the implied warranty of MERCHANTABILITY or FITNESS FOR A
#PARTICULAR PURPOSE.  See the GNU General Public License for more details.
#The GNU General Public license can be obtained from the Free Software
#Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA 02111-1307,
#USA.

sub ReadConfig
{
local($filespec)=@_;
local($varname,$len);
open(INFILE, $filespec);
while(<INFILE>)
  {
  chop;
  if($len = length $_)
    {
    if (substr($_,0,1) eq '[')
       {
         $varname=substr($_,1,$len-2);
       }
    else
       {	
	 push @$varname,$_;
       }
    }
  }
close(INFILE);
}

