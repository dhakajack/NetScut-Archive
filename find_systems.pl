#!/usr/bin/perl
#find_systems.pl find stellar systems according to search parameters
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

#Load subroutine libaries
push @INC,"/usr/u/k/kontakt/public-web/cgi-bin";
require("cgi-lib.pl");

#dummies to hold what will later be CGI values:
$present_system="Sol";
$search_name="";
$search_spectrum="";
$search_mass_lo=1;
$search_mass_hi=2;
$search_radius=50;
$search_base="Sol";
$search_x=0;
$search_y=0;
$search_z=0;

#Date Structures
package System;
sub new 
{
          my $type = shift;
          my @params = @_;
          my $self = {};
          $self->{'name'}   = $params[0];
     	  $self->{'spectrum'} = $params[1];		
          $self->{'mass'}    = $params[2];
          $self->{'x'} = $params[3]; 
          $self->{'y'} = $params[4];
          $self->{'z'} = $params[5];
          bless $self, $type;
}

package main;

sub RangeXYZ ()
{
my ($x1,$y1,$z1,$x2,$y2,$z2) = @_;
return (sqrt(($x2-$x1)**2 + ($y2-$y1)**2 + ($z2-$z1)**2));
}

sub FindBase ()
{
open (INFILE, "systems.rc");
  while (<INFILE>)
  {
  if (substr($_,0,1) eq '#'){next}        
  chop;
  my (@one_line) = split /,/;
  if ($one_line[0] eq $search_base)
     {
     $search_x = $one_line[7];
     $search_y = $one_line[8];
     $search_z = $one_line[9];
     close(INFILE);
     return(1);
     }
  }
close(INFILE);     
return(0);
}

sub CantFindBase
{
#print &PrintHeader;
print <<"ENDOFERROR";
<HTML>
<HEAD></HEAD>
<BODY>
<TABLE height=100% width=100%><TR><TD align=center>
CANNOT LOCATE THE SPECIFIED STAR SYSTEM<BR>
FROM WHICH TO MEASURE THE RADIUS<BR>
<P>
<B>PLEASE RESUBMIT<B>
</TD></TR>
</TABLE>
</BODY>
</HTML>
ENDOFERROR

return();
}

#Read the stellar system database and list systems fitting chosen criteria
sub CompileList
{
  $index=0;
  open (INFILE, "systems.rc");
  $one_system = new System;
  while (<INFILE>)
  {
  if (substr($_,0,1) eq '#'){next}        
  chop;
  my (@one_line) = split /,/;
  $one_system = new System($one_line[0],$one_line[3],$one_line[4],$one_line[7],$one_line[8],$one_line[9]);
  if ($search_name)
     {if (!($one_system->{'name'} eq $search_name)){next;}}
  if ($search_spectrum)
     {if (!($one_system->{'spectrum'} eq $search_spectrum)){next;}}
  if ($search_mass_hi || $search_mass_lo)
     {
     if (!$search_mass_hi){$search_mass_hi = 10000;}
     if (!$search_mass_lo){$search_mass_lo = 0;}
     if ($one_system->{'mass'} > $search_mass_hi || $one_system->{'mass'} < $search_mass_lo){next;}}
  if ($search_radius)
     {if (&RangeXYZ($search_x,$search_y,$search_z,$one_system->{'x'},$one_system->{'y'},$one_system->{'z'}) > 
          $search_radius){next;}}
  $results[$index++] = $one_system;
  }
  close(INFILE); 
  return();
}


sub DisplayList()
#Can use this formatted output feature to place every line in table delimiters.
{
#print &PrintHeader;
print "<HEAD></HEAD><BODY><TABLE width=100% height=100%>";
print "<TR><TD>Name</TD><TD>Spectrum</TD><TD>Mass (x Sol)</TD><TD>Range</TD></TR>";
foreach $xtm (@results)
  {
   print "<TR><TD>",$xtm->{'name'},"</TD><TD>",$xtm->{'spectrum'},"</TD><TD>",$xtm->{'mass'},
   	  "</TD><TD>";
   	  
   printf ("%4.1f",&RangeXYZ($search_x,$search_y,$search_z,$xtm->{'x'},$xtm->{'y'},$xtm->{'z'}));
   print  "</TD></TR>\n";
   }
print "</TABLE></BODY></HTML>";
return();
}

#main
#&ReadParse(*input);
if ($search_base)
   {
   if(!(&FindBase()))
   	{&CantFindBase();
   	 exit;}
   }
&CompileList();
&DisplayList();
